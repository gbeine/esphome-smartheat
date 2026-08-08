#include "smartheat.h"
#include "binary_sensor/smartheat_binary_sensor.h"
#include "switch/smartheat_switch.h"
#include "sensor/smartheat_sensor.h"
#include "number/smartheat_number.h"
#include "esphome/components/modbus/modbus_helpers.h"
#include "esphome/core/log.h"

#include <algorithm>
#include <span>
#include <utility>

namespace esphome::smartheat {

static const char *const TAG = "smartheat";

static const char *operation_kind_name(SmartHeatOperationKind kind) {
  switch (kind) {
    case SmartHeatOperationKind::READ_COIL:
      return "read_coil";
    case SmartHeatOperationKind::WRITE_COIL:
      return "write_coil";
    case SmartHeatOperationKind::READ_REGISTER:
      return "read_register";
    case SmartHeatOperationKind::WRITE_REGISTER:
      return "write_register";
    default:
      return "unknown";
  }
}

void SmartHeat::setup() {}

void SmartHeat::dump_config() {
  ESP_LOGCONFIG(TAG, "SmartHeat:");
  ESP_LOGCONFIG(TAG, "  Address: 0x%02X", this->address_);
  LOG_UPDATE_INTERVAL(this);

  for (auto *sensor : this->binary_sensors_) {
    sensor->dump_config();
  }
  for (auto *switch_ : this->switches_) {
    switch_->dump_config();
  }
  for (auto *sensor : this->sensors_) {
    sensor->dump_config();
  }
  for (auto *number : this->numbers_) {
    number->dump_config();
  }
}

void SmartHeat::update() {
  if (!this->operation_queue_.empty() || this->current_operation_.has_value()) {
    ESP_LOGW(TAG, "Skipping update, still processing requests from the previous interval");
    return;
  }

  this->ensure_read_ranges_();

  for (const auto &range : this->coil_ranges_) {
    SmartHeatOperation op{range.start_address, SmartHeatOperationKind::READ_COIL};
    op.count = range.count;
    this->operation_queue_.push_back(std::move(op));
  }
  for (const auto &range : this->register_ranges_) {
    SmartHeatOperation op{range.start_address, SmartHeatOperationKind::READ_REGISTER};
    op.count = range.count;
    this->operation_queue_.push_back(std::move(op));
  }

  this->process_queue_();
}

void SmartHeat::ensure_read_ranges_() {
  if (this->ranges_computed_)
    return;
  this->ranges_computed_ = true;

  std::vector<uint16_t> coil_addresses;
  for (auto *sensor : this->binary_sensors_) {
    coil_addresses.push_back(sensor->get_register_address());
  }
  for (auto *switch_ : this->switches_) {
    coil_addresses.push_back(switch_->get_register_address());
  }
  this->coil_ranges_ = SmartHeat::compute_ranges_(std::move(coil_addresses), modbus::MAX_NUM_OF_COILS_TO_READ);

  std::vector<uint16_t> register_addresses;
  for (auto *sensor : this->sensors_) {
    register_addresses.push_back(sensor->get_register_address());
  }
  for (auto *number : this->numbers_) {
    register_addresses.push_back(number->get_register_address());
  }
  this->register_ranges_ =
      SmartHeat::compute_ranges_(std::move(register_addresses), modbus::MAX_NUM_OF_REGISTERS_TO_READ);
}

std::vector<SmartHeatAddressRange> SmartHeat::compute_ranges_(std::vector<uint16_t> addresses, uint16_t max_span) {
  std::vector<SmartHeatAddressRange> ranges;
  if (addresses.empty())
    return ranges;

  std::sort(addresses.begin(), addresses.end());
  for (auto address : addresses) {
    if (!ranges.empty()) {
      auto &last = ranges.back();
      uint16_t candidate_count = address - last.start_address + 1;
      if (candidate_count <= max_span) {
        last.count = candidate_count;
        continue;
      }
    }
    ranges.push_back(SmartHeatAddressRange{address, 1});
  }
  return ranges;
}

void SmartHeat::queue_write_coil(uint16_t register_address, bool value, std::function<void(bool)> on_complete) {
  ESP_LOGD(TAG, "  queue write_coil address=%u value=%d", register_address, (int) value);
  SmartHeatOperation op{register_address, SmartHeatOperationKind::WRITE_COIL};
  op.write_value = value;
  op.on_coil_complete = std::move(on_complete);
  this->operation_queue_.push_front(std::move(op));
  this->process_queue_();
}

void SmartHeat::queue_write_register(uint16_t register_address, int16_t value,
                                      std::function<void(int16_t)> on_complete) {
  ESP_LOGD(TAG, "  queue write_register address=%u value=%d", register_address, value);
  SmartHeatOperation op{register_address, SmartHeatOperationKind::WRITE_REGISTER};
  op.write_value_register = value;
  op.on_register_complete = std::move(on_complete);
  this->operation_queue_.push_front(std::move(op));
  this->process_queue_();
}

void SmartHeat::process_queue_() {
  if (this->current_operation_.has_value() || this->operation_queue_.empty())
    return;

  this->current_operation_ = std::move(this->operation_queue_.front());
  this->operation_queue_.pop_front();
  const auto &op = *this->current_operation_;
  ESP_LOGD(TAG, "  send kind=%s address=%u count=%u", operation_kind_name(op.kind), op.register_address, op.count);
  switch (op.kind) {
    case SmartHeatOperationKind::WRITE_COIL: {
      uint8_t value[2] = {static_cast<uint8_t>(op.write_value ? 0xFF : 0x00), 0x00};
      this->send(static_cast<uint8_t>(modbus::ModbusFunctionCode::WRITE_SINGLE_COIL), op.register_address, 1, 2,
                 value);
      break;
    }
    case SmartHeatOperationKind::READ_REGISTER:
      this->send(static_cast<uint8_t>(SmartHeat::ANALOG_READ_FUNCTION_CODE), op.register_address, op.count);
      break;
    case SmartHeatOperationKind::WRITE_REGISTER: {
      auto raw = static_cast<uint16_t>(op.write_value_register);
      uint8_t value[2] = {static_cast<uint8_t>(raw >> 8), static_cast<uint8_t>(raw & 0xFF)};
      this->send(static_cast<uint8_t>(modbus::ModbusFunctionCode::WRITE_SINGLE_REGISTER), op.register_address, 1, 2,
                 value);
      break;
    }
    case SmartHeatOperationKind::READ_COIL:
    default:
      this->send(static_cast<uint8_t>(modbus::ModbusFunctionCode::READ_COILS), op.register_address, op.count);
      break;
  }
}

void SmartHeat::dispatch_coil_batch_(uint16_t start_address, uint16_t count, const std::vector<uint8_t> &data) {
  ESP_LOGD(TAG, "  dispatch coil batch start=%u count=%u", start_address, count);
  std::span<const uint8_t> span(data);
  for (auto *sensor : this->binary_sensors_) {
    auto address = sensor->get_register_address();
    if (address >= start_address && address < start_address + count) {
      sensor->publish_value(modbus::helpers::bit_from_packed(address - start_address, span));
    }
  }
  for (auto *switch_ : this->switches_) {
    auto address = switch_->get_register_address();
    if (address >= start_address && address < start_address + count) {
      switch_->publish_value(modbus::helpers::bit_from_packed(address - start_address, span));
    }
  }
}

void SmartHeat::dispatch_register_batch_(uint16_t start_address, uint16_t count, const std::vector<uint8_t> &data) {
  ESP_LOGD(TAG, "  dispatch register batch start=%u count=%u", start_address, count);
  std::span<const uint8_t> span(data);
  for (auto *sensor : this->sensors_) {
    auto address = sensor->get_register_address();
    if (address >= start_address && address < start_address + count) {
      auto value = modbus::helpers::payload_to_number(span, modbus::helpers::SensorValueType::S_WORD,
                                                       (address - start_address) * 2, 0xFFFF);
      sensor->publish_value(static_cast<int16_t>(value.value_or(0)));
    }
  }
  for (auto *number : this->numbers_) {
    auto address = number->get_register_address();
    if (address >= start_address && address < start_address + count) {
      auto value = modbus::helpers::payload_to_number(span, modbus::helpers::SensorValueType::S_WORD,
                                                       (address - start_address) * 2, 0xFFFF);
      number->publish_value(static_cast<int16_t>(value.value_or(0)));
    }
  }
}

void SmartHeat::on_modbus_data(const std::vector<uint8_t> &data) {
  auto op = std::move(*this->current_operation_);
  this->current_operation_.reset();
  ESP_LOGD(TAG, "  received response kind=%s address=%u count=%u", operation_kind_name(op.kind), op.register_address,
           op.count);

  switch (op.kind) {
    case SmartHeatOperationKind::WRITE_COIL:
      op.on_coil_complete(op.write_value);
      break;
    case SmartHeatOperationKind::READ_REGISTER:
      this->dispatch_register_batch_(op.register_address, op.count, data);
      break;
    case SmartHeatOperationKind::WRITE_REGISTER:
      op.on_register_complete(op.write_value_register);
      break;
    case SmartHeatOperationKind::READ_COIL:
    default:
      this->dispatch_coil_batch_(op.register_address, op.count, data);
      break;
  }

  this->process_queue_();
}

void SmartHeat::on_modbus_error(uint8_t function_code, uint8_t exception_code) {
  const auto &op = *this->current_operation_;
  ESP_LOGD(TAG, "  modbus error kind=%s address=%u count=%u", operation_kind_name(op.kind), op.register_address,
           op.count);
  ESP_LOGW(TAG, "Modbus error accessing register %u (count %u): function 0x%02X, exception 0x%02X",
           op.register_address, op.count, function_code, exception_code);
  this->current_operation_.reset();

  this->process_queue_();
}

bool SmartHeat::on_modbus_no_response() {
  const auto &op = *this->current_operation_;
  ESP_LOGD(TAG, "  modbus no_response kind=%s address=%u count=%u", operation_kind_name(op.kind), op.register_address,
           op.count);
  ESP_LOGW(TAG, "No response accessing register %u (count %u)", op.register_address, op.count);
  this->current_operation_.reset();

  this->process_queue_();
  return false;
}

}  // namespace esphome::smartheat

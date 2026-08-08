#pragma once

#include "esphome/core/component.h"
#include "esphome/components/modbus/modbus.h"

#include <deque>
#include <functional>
#include <optional>
#include <vector>

namespace esphome::smartheat {

class SmartHeatBinarySensor;
class SmartHeatSwitch;
class SmartHeatSensor;
class SmartHeatNumber;

enum class SmartHeatOperationKind {
  READ_COIL,
  WRITE_COIL,
  READ_REGISTER,
  WRITE_REGISTER,
};

struct SmartHeatOperation {
  uint16_t register_address;
  SmartHeatOperationKind kind;
  uint16_t count{1};  // number of coils/registers; >1 only for batched reads
  bool write_value{false};
  int16_t write_value_register{0};
  std::function<void(bool)> on_coil_complete;
  std::function<void(int16_t)> on_register_complete;
};

struct SmartHeatAddressRange {
  uint16_t start_address;
  uint16_t count;
};

class SmartHeat : public PollingComponent, public modbus::ModbusClientDevice {
 public:
  // Analog values are read as holding registers; switching to input registers (if a device turns
  // out to expose them that way instead) is a one-line change here.
  static constexpr auto ANALOG_READ_FUNCTION_CODE = modbus::ModbusFunctionCode::READ_HOLDING_REGISTERS;

  void setup() override;
  void dump_config() override;
  void update() override;

  void on_modbus_data(const std::vector<uint8_t> &data) override;
  void on_modbus_error(uint8_t function_code, uint8_t exception_code) override;
  bool on_modbus_no_response() override;

  void add_binary_sensor(SmartHeatBinarySensor *binary_sensor) { this->binary_sensors_.push_back(binary_sensor); }
  void add_switch(SmartHeatSwitch *switch_) { this->switches_.push_back(switch_); }
  void add_sensor(SmartHeatSensor *sensor) { this->sensors_.push_back(sensor); }
  void add_number(SmartHeatNumber *number) { this->numbers_.push_back(number); }

  /// Queue a coil write, jumped to the front of the queue so toggling a switch feels responsive.
  void queue_write_coil(uint16_t register_address, bool value, std::function<void(bool)> on_complete);
  /// Queue a holding register write, jumped to the front of the queue so editing a number feels responsive.
  void queue_write_register(uint16_t register_address, int16_t value, std::function<void(int16_t)> on_complete);

 protected:
  void process_queue_();
  /// Compute (once) the coil/register ranges spanning all registered nodes, batching adjacent
  /// addresses into as few Modbus range reads as possible.
  void ensure_read_ranges_();
  void dispatch_coil_batch_(uint16_t start_address, uint16_t count, const std::vector<uint8_t> &data);
  void dispatch_register_batch_(uint16_t start_address, uint16_t count, const std::vector<uint8_t> &data);
  static std::vector<SmartHeatAddressRange> compute_ranges_(std::vector<uint16_t> addresses, uint16_t max_span);

  std::vector<SmartHeatBinarySensor *> binary_sensors_;
  std::vector<SmartHeatSwitch *> switches_;
  std::vector<SmartHeatSensor *> sensors_;
  std::vector<SmartHeatNumber *> numbers_;
  std::vector<SmartHeatAddressRange> coil_ranges_;
  std::vector<SmartHeatAddressRange> register_ranges_;
  bool ranges_computed_{false};
  std::deque<SmartHeatOperation> operation_queue_;
  /// The operation currently on the wire, awaiting a response. Kept separate from
  /// operation_queue_ so that queue_write_coil/queue_write_register (which push_front to jump
  /// the line) can never desync from the operation that was actually sent.
  std::optional<SmartHeatOperation> current_operation_;
};

}  // namespace esphome::smartheat

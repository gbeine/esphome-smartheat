#include "smartheat_number.h"
#include "esphome/core/log.h"

#include <string>

namespace esphome::smartheat {

static const char *const TAG = "smartheat.number";

void SmartHeatNumber::setup() { this->parent_->add_number(this); }

void SmartHeatNumber::dump_config() {
  LOG_NUMBER("", "SmartHeat Number", this);
  ESP_LOGCONFIG(TAG, "  Register Address: %u", this->register_address_);
  ESP_LOGCONFIG(TAG, "  Range: %.0f .. %.0f", this->traits.get_min_value(), this->traits.get_max_value());
  if (this->has_states()) {
    std::string states_str;
    for (size_t i = 0; i < this->states_.size(); i++) {
      if (i > 0)
        states_str += ", ";
      states_str += std::to_string(this->states_[i]);
    }
    ESP_LOGCONFIG(TAG, "  States: %s", states_str.c_str());
  }
}

void SmartHeatNumber::control(float value) {
  auto raw_value = static_cast<int16_t>(value);
  ESP_LOGD(TAG, "  write address=%u value=%d", this->register_address_, raw_value);
  if (this->has_states()) {
    bool valid = false;
    for (auto allowed : this->states_) {
      if (allowed == raw_value) {
        valid = true;
        break;
      }
    }
    if (!valid) {
      ESP_LOGE(TAG, "Register %u value %d is not a valid state, write rejected", this->register_address_, raw_value);
      return;
    }
  }
  this->parent_->queue_write_register(this->register_address_, raw_value,
                                       [this](int16_t acked_value) { this->publish_state(acked_value); });
}

void SmartHeatNumber::publish_value(int16_t value) {
  ESP_LOGD(TAG, "  read address=%u value=%d", this->register_address_, value);
  if (this->has_states()) {
    bool valid = false;
    for (auto allowed : this->states_) {
      if (allowed == value) {
        valid = true;
        break;
      }
    }
    if (!valid) {
      ESP_LOGE(TAG, "Register %u value %d is not a valid state, keeping previous value", this->register_address_,
               value);
      return;
    }
  } else if (value < this->traits.get_min_value() || value > this->traits.get_max_value()) {
    ESP_LOGW(TAG, "Register %u value %d is outside expected range [%.0f, %.0f]", this->register_address_, value,
             this->traits.get_min_value(), this->traits.get_max_value());
  }
  this->publish_state(value);
}

}  // namespace esphome::smartheat

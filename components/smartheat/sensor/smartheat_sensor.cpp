#include "smartheat_sensor.h"
#include "esphome/core/log.h"

#include <string>

namespace esphome::smartheat {

static const char *const TAG = "smartheat.sensor";

void SmartHeatSensor::setup() { this->parent_->add_sensor(this); }

void SmartHeatSensor::dump_config() {
  LOG_SENSOR("", "SmartHeat Sensor", this);
  ESP_LOGCONFIG(TAG, "  Register Address: %u", this->register_address_);
  ESP_LOGCONFIG(TAG, "  Range: %d .. %d", static_cast<int>(this->min_value_), static_cast<int>(this->max_value_));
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

void SmartHeatSensor::publish_value(int16_t value) {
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
  } else if (value < this->min_value_ || value > this->max_value_) {
    ESP_LOGW(TAG, "Register %u value %d is outside expected range [%d, %d]", this->register_address_, value,
             static_cast<int>(this->min_value_), static_cast<int>(this->max_value_));
  }
  this->publish_state(value);
}

}  // namespace esphome::smartheat

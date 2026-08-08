#include "smartheat_binary_sensor.h"
#include "esphome/core/log.h"

namespace esphome::smartheat {

static const char *const TAG = "smartheat.binary_sensor";

void SmartHeatBinarySensor::setup() { this->parent_->add_binary_sensor(this); }

void SmartHeatBinarySensor::dump_config() {
  LOG_BINARY_SENSOR("", "SmartHeat Binary Sensor", this);
  ESP_LOGCONFIG(TAG, "  Register Address: %u", this->register_address_);
}

void SmartHeatBinarySensor::publish_value(bool state) {
  ESP_LOGD(TAG, "  read address=%u state=%d", this->register_address_, (int) state);
  this->publish_state(state);
}

}  // namespace esphome::smartheat

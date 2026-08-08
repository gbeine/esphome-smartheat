#include "smartheat_switch.h"
#include "esphome/core/log.h"

namespace esphome::smartheat {

static const char *const TAG = "smartheat.switch";

void SmartHeatSwitch::setup() { this->parent_->add_switch(this); }

void SmartHeatSwitch::dump_config() {
  LOG_SWITCH("", "SmartHeat Switch", this);
  ESP_LOGCONFIG(TAG, "  Register Address: %u", this->register_address_);
}

void SmartHeatSwitch::write_state(bool state) {
  ESP_LOGD(TAG, "  write address=%u state=%d", this->register_address_, (int) state);
  this->parent_->queue_write_coil(this->register_address_, state,
                                   [this](bool acked_state) { this->publish_state(acked_state); });
}

void SmartHeatSwitch::publish_value(bool state) {
  ESP_LOGD(TAG, "  read address=%u state=%d", this->register_address_, (int) state);
  this->publish_state(state);
}

}  // namespace esphome::smartheat

#pragma once

#include "esphome/core/component.h"
#include "esphome/components/switch/switch.h"

#include "../smartheat.h"

namespace esphome::smartheat {

class SmartHeatSwitch : public switch_::Switch, public Component {
 public:
  void set_parent(SmartHeat *parent) { this->parent_ = parent; }
  void set_register_address(uint16_t register_address) { this->register_address_ = register_address; }

  uint16_t get_register_address() const { return this->register_address_; }

  void setup() override;
  void dump_config() override;
  /// Publish a value read by the hub as part of a batched coil range read.
  void publish_value(bool state);

 protected:
  void write_state(bool state) override;

  SmartHeat *parent_{nullptr};
  uint16_t register_address_{0};
};

}  // namespace esphome::smartheat

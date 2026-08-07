#pragma once

#include "esphome/core/component.h"
#include "esphome/components/number/number.h"

#include "../smartheat.h"

#include <vector>

namespace esphome::smartheat {

class SmartHeatNumber : public number::Number, public Component {
 public:
  void set_parent(SmartHeat *parent) { this->parent_ = parent; }
  void set_register_address(uint16_t register_address) { this->register_address_ = register_address; }
  void set_states(const std::vector<int16_t> &states) { this->states_ = states; }

  uint16_t get_register_address() const { return this->register_address_; }
  const std::vector<int16_t> &get_states() const { return this->states_; }
  bool has_states() const { return !this->states_.empty(); }

  void setup() override;
  void dump_config() override;
  /// Validate and publish a value read by the hub as part of a batched register range read.
  void publish_value(int16_t value);

 protected:
  void control(float value) override;

  SmartHeat *parent_{nullptr};
  uint16_t register_address_{0};
  std::vector<int16_t> states_;
};

}  // namespace esphome::smartheat

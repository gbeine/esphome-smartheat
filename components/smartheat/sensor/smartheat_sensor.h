#pragma once

#include "esphome/core/component.h"
#include "esphome/components/sensor/sensor.h"

#include "../smartheat.h"

#include <vector>

namespace esphome::smartheat {

class SmartHeatSensor : public sensor::Sensor, public Component {
 public:
  void set_parent(SmartHeat *parent) { this->parent_ = parent; }
  void set_register_address(uint16_t register_address) { this->register_address_ = register_address; }
  void set_min_value(int32_t min_value) { this->min_value_ = min_value; }
  void set_max_value(int32_t max_value) { this->max_value_ = max_value; }
  void set_states(const std::vector<int16_t> &states) { this->states_ = states; }

  uint16_t get_register_address() const { return this->register_address_; }
  int32_t get_min_value() const { return this->min_value_; }
  int32_t get_max_value() const { return this->max_value_; }
  const std::vector<int16_t> &get_states() const { return this->states_; }
  bool has_states() const { return !this->states_.empty(); }

  void setup() override;
  void dump_config() override;
  /// Validate and publish a value read by the hub as part of a batched register range read.
  void publish_value(int16_t value);

 protected:
  SmartHeat *parent_{nullptr};
  uint16_t register_address_{0};
  int32_t min_value_{0};
  int32_t max_value_{0};
  std::vector<int16_t> states_;
};

}  // namespace esphome::smartheat

# ESPhome component for SmartHeat heat pump

This component allows you to use an ESPHome device to control a SmartHeat heat pump over Modbus.


This component allows you to use an ESPHome device to emulate Technische Alternative nodes on a CAN bus.

## Use it as an external component

```yaml
external_components:
  - source:
      type: git
      url: https://c0d3.sh/smarthome/esphome-smartheat.git
      ref: main
      path: components
    components: [ smartheat ]
    refresh: 1d
```

## Configuration

A uart device and a Modbus must be available:

```yaml
uart:
  - id: modbus_uart
    baud_rate: 19200 # SmartHeat Modbus default
    tx_pin: 4
    rx_pin: 36
    data_bits: 8 # SmartHeat Modbus default
    parity: NONE # SmartHeat Modbus default
    stop_bits: 2 # SmartHeat Modbus default

modbus:
  id: smartheat_modbus_client
  uart_id: modbus_uart
  role: client
```

Define the SmartHeat platform:

```yaml
smartheat:
  - id: smartheat_hub
    modbus_id: smartheat_modbus_client
    smartheat_address: 0x1 # SmartHeat default address for heat pump
    setup_priority: -10 # optional
    update_interval: 5s # optional, default is 60s
    language: de # optional, default is 'en', used for naming the items
```

## Sensor configuration (read onlu)

```yaml
sensor:
  - platform: smartheat
    id: smartheat_analog7
    address: 7 # the analog address from the list (R only)
    state_topic: ${mqtt_smartheat_topic}/analog7
    web_server:
      sorting_group_id: webserver_smartheat_sensors

binary_sensor:
  - platform: smartheat
    id: smartheat_digital1
    address: 1 # the digital address from the list (R only)
    state_topic: ${mqtt_smartheat_topic}/digital1
    web_server:
      sorting_group_id: webserver_smartheat_binary_sensors
```

## Actor configuration (read/write)

```yaml
number:
  - platform: smartheat
    id: smartheat_analog1
    address: 1 # the analog address from the list (R/W only)
    state_topic: ${mqtt_smartheat_topic}/analog1
    command_topic: ${mqtt_smartheat_topic}/analog1/command
    web_server:
      sorting_group_id: webserver_smartheat_numbers

switch:
  - platform: smartheat
    id: smartheat_digital26
    address: 26 # the digital address from the list (R/W only)
    state_topic: ${mqtt_canbus_topic}/digital26
    command_topic: ${mqtt_canbus_topic}/digital26/command
    web_server:
      sorting_group_id: webserver_smartheat_switches
```

## Supporting functions

Dumping the log on request is possible:

```yaml
button:
  - platform: template
    name: "Dump TA Config"
    entity_category: diagnostic
    on_press:
      - lambda: |-
          id(smartheat_hub).dump_config();
    web_server:
      sorting_group_id: webserver_status
```

Logging tags follow the common scheme:

```yaml
logger:
  level: DEBUG
  initial_level: DEBUG
  logs:
    smartheat: DEBUG
    smartheat.binary_sensor: DEBUG
    smartheat.number: DEBUG
    smartheat.sensor: DEBUG
    smartheat.switch: DEBUG
```

## Building and running

- Run `make init-dev` to set up the development environment.
- Run `make build` (or just `make`) to build the component.
- Run `make run` to run the component on an ESP device.

### Hint regarding compiling errors

For compiling a project with the component, the following options MUST be present in the ESPhome YAML.
You don't need to declare any items below the keys, but if they are missing, compiling SmartHeat fails.

```yaml
number:
switch:
sensor:
binary_sensor:
```

Gerrit Beine, mail@gerritbeine.com

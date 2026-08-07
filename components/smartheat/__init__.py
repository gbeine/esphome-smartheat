import esphome.codegen as cg
from esphome.components import modbus
import esphome.config_validation as cv
from esphome.const import CONF_ID, CONF_UPDATE_INTERVAL

DEPENDENCIES = ["modbus"]
MULTI_CONF = True

CONF_MODBUS_ID = "modbus_id"
CONF_SMARTHEAT_ADDRESS = "smartheat_address"
CONF_SMARTHEAT_ID = "smartheat_id"
CONF_LANGUAGE = "language"

MIN_UPDATE_INTERVAL_MS = 5000
LANGUAGES = ["en", "de"]

smartheat_ns = cg.esphome_ns.namespace("smartheat")
SmartHeat = smartheat_ns.class_(
    "SmartHeat", cg.PollingComponent, modbus.ModbusClientDevice
)


def _validate_update_interval(config):
    if config[CONF_UPDATE_INTERVAL].total_milliseconds < MIN_UPDATE_INTERVAL_MS:
        raise cv.Invalid(
            f"update_interval must be at least {MIN_UPDATE_INTERVAL_MS}ms (5s)"
        )
    return config


CONFIG_SCHEMA = cv.All(
    cv.Schema(
        {
            cv.GenerateID(): cv.declare_id(SmartHeat),
            cv.GenerateID(CONF_MODBUS_ID): cv.use_id(modbus.ModbusClient),
            cv.Required(CONF_SMARTHEAT_ADDRESS): cv.hex_uint8_t,
            cv.Optional(CONF_LANGUAGE, default="en"): cv.one_of(*LANGUAGES, lower=True),
        }
    ).extend(cv.polling_component_schema("60s")),
    _validate_update_interval,
)


async def to_code(config):
    var = cg.new_Pvariable(config[CONF_ID])
    await cg.register_component(var, config)

    parent = await cg.get_variable(config[CONF_MODBUS_ID])
    cg.add(var.set_parent(parent))
    cg.add(var.set_address(config[CONF_SMARTHEAT_ADDRESS]))

import esphome.codegen as cg
from esphome.components import switch
import esphome.config_validation as cv
from esphome.const import CONF_ADDRESS, CONF_NAME
import esphome.final_validate as fv

from .. import CONF_LANGUAGE, CONF_SMARTHEAT_ID, SmartHeat, smartheat_ns

DEPENDENCIES = ["smartheat"]

SmartHeatSwitch = smartheat_ns.class_("SmartHeatSwitch", switch.Switch, cg.Component)

# Registers hard coded per known address, keyed by BMS address.
# Backed by a coil register (function 01 read / 05 write), so the register
# type itself doesn't need to be tracked per address.
KNOWN_ADDRESSES = {
    26: {
        "register_address": 26,
        "name": {
            "en": "Modbus check trigger",
            "de": "Modbus Check",
        },
    },
    27: {
        "register_address": 27,
        "name": {
            "en": "Fault reset via remote maintenance",
            "de": "Fehlerreset über Fernwartung",
        },
    },
    29: {
        "register_address": 29,
        "name": {
            "en": "Next history entry",
            "de": "naechster History Eintrag",
        },
    },
    30: {
        "register_address": 30,
        "name": {
            "en": "Previous history entry",
            "de": "vorherigerer History Eintrag",
        },
    },
}


def _validate_address(value):
    value = cv.positive_int(value)
    if value not in KNOWN_ADDRESSES:
        raise cv.Invalid(f"address {value} is not a known SmartHeat switch address")
    return value


def _default_name_from_address(value):
    # Runs before the entity base schema's own validation, which otherwise treats a
    # missing name (with an explicit id:) as an internal, UI-hidden entity. Injecting a
    # placeholder name here keeps the entity visible; _final_validate corrects it to the
    # hub's configured language below.
    if isinstance(value, dict) and CONF_NAME not in value:
        info = KNOWN_ADDRESSES.get(value.get(CONF_ADDRESS))
        if info is not None:
            value[CONF_NAME] = info["name"]["en"]
    return value


CONFIG_SCHEMA = cv.All(
    _default_name_from_address,
    switch.switch_schema(SmartHeatSwitch).extend(
        {
            cv.GenerateID(CONF_SMARTHEAT_ID): cv.use_id(SmartHeat),
            cv.Required(CONF_ADDRESS): _validate_address,
        }
    ),
)


def _final_validate(config):
    info = KNOWN_ADDRESSES[config[CONF_ADDRESS]]
    if config[CONF_NAME] != info["name"]["en"]:
        return config

    fconf = fv.full_config.get()
    hub_path = fconf.get_path_for_id(config[CONF_SMARTHEAT_ID])[:-1]
    hub_config = fconf.get_config_for_path(hub_path)
    language = hub_config[CONF_LANGUAGE]

    config[CONF_NAME] = info["name"][language]
    return config


FINAL_VALIDATE_SCHEMA = _final_validate


async def to_code(config):
    var = await switch.new_switch(config)
    await cg.register_component(var, config)

    parent = await cg.get_variable(config[CONF_SMARTHEAT_ID])
    cg.add(var.set_parent(parent))

    info = KNOWN_ADDRESSES[config[CONF_ADDRESS]]
    cg.add(var.set_register_address(info["register_address"]))

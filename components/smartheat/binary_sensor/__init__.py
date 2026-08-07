import esphome.codegen as cg
from esphome.components import binary_sensor
import esphome.config_validation as cv
from esphome.const import CONF_ADDRESS, CONF_NAME
import esphome.final_validate as fv

from .. import CONF_LANGUAGE, CONF_SMARTHEAT_ID, SmartHeat, smartheat_ns

DEPENDENCIES = ["smartheat"]

SmartHeatBinarySensor = smartheat_ns.class_(
    "SmartHeatBinarySensor", binary_sensor.BinarySensor, cg.Component
)

# Registers hard coded per known address, keyed by BMS address.
# Binary sensors are always backed by a coil register (function 01/0F), so
# the register type itself doesn't need to be tracked per address.
KNOWN_ADDRESSES = {
    1: {
        "register_address": 1,
        "name": {
            "en": "DI1: LP & HP in series",
            "de": "DI1: ND & HD in Reihe",
        },
    },
    2: {
        "register_address": 2,
        "name": {
            "en": "DI2: Flow monitoring source",
            "de": "DI2: Strömungsüberwachung Quelle",
        },
    },
    3: {
        "register_address": 3,
        "name": {
            "en": "DI3: Flow monitoring sink",
            "de": "DI3: Strömung Senke",
        },
    },
    4: {
        "register_address": 4,
        "name": {
            "en": "DI4: Auxiliary heater",
            "de": "DI4: Zusatzheizung",
        },
    },
    5: {
        "register_address": 5,
        "name": {
            "en": "DI5: Compressor overload",
            "de": "DI5: Verdichter Oberlast",
        },
    },
    6: {
        "register_address": 6,
        "name": {
            "en": "DI6: Actuator monitoring",
            "de": "DI6: Aktorüberwachung",
        },
    },
    7: {
        "register_address": 7,
        "name": {
            "en": "DI7: External thermostat / leakage alarm",
            "de": "DI7: Thermostat extern / Meldung Leckage",
        },
    },
    8: {
        "register_address": 8,
        "name": {
            "en": "DI8: Remote On/Off",
            "de": "DI8: Fern Ein/Aus",
        },
    },
    9: {
        "register_address": 9,
        "name": {
            "en": "DI9: Smart grid 1 / heating",
            "de": "DI9: Smartgrid1 / Heizen",
        },
    },
    10: {
        "register_address": 10,
        "name": {
            "en": "DI10: Smart grid 2 / cooling",
            "de": "DI10: Smartgrid2 / Kühlen",
        },
    },
    11: {
        "register_address": 11,
        "name": {
            "en": "NO1: Source request",
            "de": "NO1: Quellenanforderung",
        },
    },
    12: {
        "register_address": 12,
        "name": {
            "en": "NO2: Heating request",
            "de": "NO2: Heizanforderung",
        },
    },
    13: {
        "register_address": 13,
        "name": {
            "en": "NO3: Hot water request",
            "de": "NO3: Warmwasseranforderung",
        },
    },
    14: {
        "register_address": 14,
        "name": {
            "en": "NO4: Cooling/heating contact",
            "de": "NO4: Kühl-Heiz-Kontakt",
        },
    },
    15: {
        "register_address": 15,
        "name": {
            "en": "NO5: 4-way valve",
            "de": "NO5: 4Wege Ventil",
        },
    },
    16: {
        "register_address": 16,
        "name": {
            "en": "NO6: Auxiliary heater",
            "de": "NO6: Zusatzheizung",
        },
    },
    17: {
        "register_address": 17,
        "name": {
            "en": "NO7: Collective fault alarm",
            "de": "NO7: Sammelstörmeldung",
        },
    },
    18: {
        "register_address": 18,
        "name": {
            "en": "NO8: Operation signal or charge pump",
            "de": "NO8: Betriebmeldung oder Ladepumpe",
        },
    },
    19: {
        "register_address": 19,
        "name": {
            "en": "NO9: Generator 1",
            "de": "NO9: Erzeuger 1",
        },
    },
    20: {
        "register_address": 20,
        "name": {
            "en": "NO10: Generator 2",
            "de": "NO10: Erzeuger 2",
        },
    },
    21: {
        "register_address": 21,
        "name": {
            "en": "NO11: Generator 3 / EVI valve compressor 1",
            "de": "NO11: Erzeuger 3 / EVI Ventil Verdichter 1",
        },
    },
    22: {
        "register_address": 22,
        "name": {
            "en": "NO12: Generator 4 / EVI valve compressor 2",
            "de": "NO12: Erzeuger 4 / EVI Ventil Verdichter 2",
        },
    },
    23: {
        "register_address": 23,
        "name": {
            "en": "Heating: with setback value",
            "de": "Heizen: mit Absenkwert",
        },
    },
    24: {
        "register_address": 24,
        "name": {
            "en": "Cooling: with setback value",
            "de": "Kühlen: mit Absenkwert",
        },
    },
    25: {
        "register_address": 25,
        "name": {
            "en": "Hot water: with setback value",
            "de": "Warmwasser: mit Absenkwert",
        },
    },
    28: {
        "register_address": 28,
        "name": {
            "en": "System: switched off",
            "de": "System: ausgeschaltet",
        },
    },
    31: {
        "register_address": 31,
        "name": {
            "en": "Status mixer board mixer 1 pump",
            "de": "Status Mischerboard Mischer 1 Pumpe",
        },
    },
    32: {
        "register_address": 32,
        "name": {
            "en": "Status mixer board mixer 2 pump",
            "de": "Status Mischerboard Mischer 2 Pumpe",
        },
    },
    33: {
        "register_address": 33,
        "name": {
            "en": "Status mixer board mixer 3 pump",
            "de": "Status Mischerboard Mischer 3 Pumpe",
        },
    },
    34: {
        "register_address": 34,
        "name": {
            "en": "Status mixer board mixer 4 pump",
            "de": "Status Mischerboard Mischer 4 Pumpe",
        },
    },
}


def _validate_address(value):
    value = cv.positive_int(value)
    if value not in KNOWN_ADDRESSES:
        raise cv.Invalid(f"address {value} is not a known SmartHeat binary sensor address")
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
    binary_sensor.binary_sensor_schema(SmartHeatBinarySensor).extend(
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
    var = await binary_sensor.new_binary_sensor(config)
    await cg.register_component(var, config)

    parent = await cg.get_variable(config[CONF_SMARTHEAT_ID])
    cg.add(var.set_parent(parent))

    info = KNOWN_ADDRESSES[config[CONF_ADDRESS]]
    cg.add(var.set_register_address(info["register_address"]))

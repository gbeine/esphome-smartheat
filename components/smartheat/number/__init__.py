import esphome.codegen as cg
from esphome.components import number
import esphome.config_validation as cv
from esphome.const import CONF_ADDRESS, CONF_NAME, CONF_UNIT_OF_MEASUREMENT
import esphome.final_validate as fv

from .. import CONF_LANGUAGE, CONF_SMARTHEAT_ID, SmartHeat, smartheat_ns

DEPENDENCIES = ["smartheat"]

SmartHeatNumber = smartheat_ns.class_("SmartHeatNumber", number.Number, cg.Component)

# Registers hard coded per known address, keyed by BMS address.
# Backed by a holding register (function 03 read / 06 write), one 16-bit
# signed register per address. min_value/max_value are the raw register
# bounds (whatever scale the source table used); the register value itself
# is read/written as-is (no conversion), and scaling to a physical unit is
# left to the consumer.
KNOWN_ADDRESSES = {
    1: {
        "register_address": 1,
        "name": {
            "en": "Heating: setpoint",
            "de": "Heizen: Sollwert",
        },
        "unit": "°C",
        "min_value": -200,
        "max_value": 900,
    },
    2: {
        "register_address": 2,
        "name": {
            "en": "Cooling: setpoint",
            "de": "Kühlen: Sollwert",
        },
        "unit": "°C",
        "min_value": -200,
        "max_value": 900,
    },
    3: {
        "register_address": 3,
        "name": {
            "en": "Hot water: setpoint",
            "de": "Warmwasser: Sollwert",
        },
        "unit": "°C",
        "min_value": -200,
        "max_value": 900,
    },
    4: {
        "register_address": 4,
        "name": {
            "en": "Heating: setback mode setpoint",
            "de": "Heizen: Sollwert Absenkmodus",
        },
        "unit": "°C",
        "min_value": -200,
        "max_value": 900,
    },
    5: {
        "register_address": 5,
        "name": {
            "en": "Cooling: setback mode setpoint",
            "de": "Kühlen: Sollwert Absenkmodus",
        },
        "unit": "°C",
        "min_value": -200,
        "max_value": 900,
    },
    6: {
        "register_address": 6,
        "name": {
            "en": "Hot water: setback mode setpoint",
            "de": "Warmwasser: Sollwert Absenkmodus",
        },
        "unit": "°C",
        "min_value": -200,
        "max_value": 900,
    },
    57: {
        "register_address": 57,
        "name": {
            "en": "Speed limitation inverter heating",
            "de": "Drehzahlbegrenzung Inverter Heizen",
        },
        "unit": "%",
        "min_value": 0,
        "max_value": 1000,
    },
    58: {
        "register_address": 58,
        "name": {
            "en": "Speed limitation inverter cooling",
            "de": "Drehzahlbegrenzung Inverter Kühlen",
        },
        "unit": "%",
        "min_value": 0,
        "max_value": 1000,
    },
    59: {
        "register_address": 59,
        "name": {
            "en": "Speed limitation inverter hot water",
            "de": "Drehzahlbegrenzung Inverter Warmwasser",
        },
        "unit": "%",
        "min_value": 0,
        "max_value": 1000,
    },
    63: {
        "register_address": 63,
        "name": {
            "en": "Heating setpoint mixer internal or mixer board mixer 1",
            "de": "Heizsollwert Mischer intern oder Mischerboard Mischer 1",
        },
        "unit": "°C",
        "min_value": 70,
        "max_value": 900,
    },
    64: {
        "register_address": 64,
        "name": {
            "en": "Heating setpoint setback mixer internal or mixer board mixer 1",
            "de": "Heizsollwert Absenkung Mischer intern oder Mischerboard Mischer 1",
        },
        "unit": "°C",
        "min_value": 70,
        "max_value": 900,
    },
    66: {
        "register_address": 66,
        "name": {
            "en": "Cooling setpoint mixer internal or mixer board mixer 1",
            "de": "Kühlsollwert Mischer intern oder Mischerboard Mischer 1",
        },
        "unit": "°C",
        "min_value": 70,
        "max_value": 900,
    },
    67: {
        "register_address": 67,
        "name": {
            "en": "Cooling setpoint setback mixer internal or mixer board mixer 1",
            "de": "Kühlsollwert Absenkung Mischer intern oder Mischerboard Mischer 1",
        },
        "unit": "°C",
        "min_value": 70,
        "max_value": 900,
    },
    72: {
        "register_address": 72,
        "name": {
            "en": "Heating setpoint mixer board mixer 2",
            "de": "Heizsollwert Mischerboard Mischer 2",
        },
        "unit": "°C",
        "min_value": 70,
        "max_value": 900,
    },
    73: {
        "register_address": 73,
        "name": {
            "en": "Heating setpoint setback mixer board mixer 2",
            "de": "Heizsollwert Absenkung Mischerboard Mischer 2",
        },
        "unit": "°C",
        "min_value": 70,
        "max_value": 900,
    },
    75: {
        "register_address": 75,
        "name": {
            "en": "Cooling setpoint mixer board mixer 2",
            "de": "Kühlsollwert Mischerboard Mischer 2",
        },
        "unit": "°C",
        "min_value": 70,
        "max_value": 900,
    },
    76: {
        "register_address": 76,
        "name": {
            "en": "Cooling setpoint setback mixer board mixer 2",
            "de": "Kühlsollwert Absenkung Mischerboard Mischer 2",
        },
        "unit": "°C",
        "min_value": 70,
        "max_value": 900,
    },
    81: {
        "register_address": 81,
        "name": {
            "en": "Heating setpoint mixer board mixer 3",
            "de": "Heizsollwert Mischerboard Mischer 3",
        },
        "unit": "°C",
        "min_value": 70,
        "max_value": 900,
    },
    82: {
        "register_address": 82,
        "name": {
            "en": "Heating setpoint setback mixer board mixer 3",
            "de": "Heizsollwert Absenkung Mischerboard Mischer 3",
        },
        "unit": "°C",
        "min_value": 70,
        "max_value": 900,
    },
    84: {
        "register_address": 84,
        "name": {
            "en": "Cooling setpoint mixer board mixer 3",
            "de": "Kühlsollwert Mischerboard Mischer 3",
        },
        "unit": "°C",
        "min_value": 70,
        "max_value": 900,
    },
    85: {
        "register_address": 85,
        "name": {
            "en": "Cooling setpoint setback mixer board mixer 3",
            "de": "Kühlsollwert Absenkung Mischerboard Mischer 3",
        },
        "unit": "°C",
        "min_value": 70,
        "max_value": 900,
    },
    90: {
        "register_address": 90,
        "name": {
            "en": "Heating setpoint mixer board mixer 4",
            "de": "Heizsollwert Mischerboard Mischer 4",
        },
        "unit": "°C",
        "min_value": 70,
        "max_value": 900,
    },
    91: {
        "register_address": 91,
        "name": {
            "en": "Heating setpoint setback mixer board mixer 4",
            "de": "Heizsollwert Absenkung Mischerboard Mischer 4",
        },
        "unit": "°C",
        "min_value": 70,
        "max_value": 900,
    },
    93: {
        "register_address": 93,
        "name": {
            "en": "Cooling setpoint mixer board mixer 4",
            "de": "Kühlsollwert Mischerboard Mischer 4",
        },
        "unit": "°C",
        "min_value": 70,
        "max_value": 900,
    },
    94: {
        "register_address": 94,
        "name": {
            "en": "Cooling setpoint setback mixer board mixer 4",
            "de": "Kühlsollwert Absenkung Mischerboard Mischer 4",
        },
        "unit": "°C",
        "min_value": 70,
        "max_value": 900,
    },
    # Integer numbers: unit "" and states are used verbatim (no scaling); states, when
    # present, are the only accepted raw register values, for both reads and writes.
    209: {
        "register_address": 209,
        "name": {
            "en": "Operating mode via web control",
            "de": "Betriebsmodus über Webcontroll",
        },
        "unit": "",
        "min_value": 0,
        "max_value": 3,
        "states": [0, 1, 2, 3],
    },
    210: {
        "register_address": 210,
        "name": {
            "en": "Manual mode heating/cooling",
            "de": "Handbetrieb Heizen Kühlen",
        },
        "unit": "",
        "min_value": 0,
        "max_value": 3,
        "states": [0, 1, 2, 3],
    },
    262: {
        "register_address": 262,
        "name": {
            "en": "Number of defrost cycles",
            "de": "Anzahl_Abtauvorgaenge",
        },
        "unit": "",
        "min_value": 0,
        "max_value": 32767,
    },
    265: {
        "register_address": 265,
        "name": {
            "en": "Memory number in history",
            "de": "Speichernummer in der Historie",
        },
        "unit": "",
        "min_value": 0,
        "max_value": 999,
    },
    285: {
        "register_address": 285,
        "name": {
            "en": "Replace generator on activation",
            "de": "ersetze Erzeuger bei Aktivierung",
        },
        "unit": "",
        "min_value": 0,
        "max_value": 1,
    },
    286: {
        "register_address": 286,
        "name": {
            "en": "Mixer 1 activation area B",
            "de": "Mischer1 Aktivierung Bereich B",
        },
        "unit": "",
        "min_value": 0,
        "max_value": 1,
        "states": [0, 1],
    },
    287: {
        "register_address": 287,
        "name": {
            "en": "Mixer 2 activation area B",
            "de": "Mischer2 Aktivierung Bereich B",
        },
        "unit": "",
        "min_value": 0,
        "max_value": 1,
        "states": [0, 1],
    },
    288: {
        "register_address": 288,
        "name": {
            "en": "Mixer 3 activation area B",
            "de": "Mischer3 Aktivierung Bereich B",
        },
        "unit": "",
        "min_value": 0,
        "max_value": 1,
        "states": [0, 1],
    },
    289: {
        "register_address": 289,
        "name": {
            "en": "Mixer 4 activation area B",
            "de": "Mischer4 Aktivierung Bereich B",
        },
        "unit": "",
        "min_value": 0,
        "max_value": 1,
        "states": [0, 1],
    },
}


def _validate_address(value):
    value = cv.positive_int(value)
    if value not in KNOWN_ADDRESSES:
        raise cv.Invalid(f"address {value} is not a known SmartHeat number address")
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
    number.number_schema(SmartHeatNumber).extend(
        {
            cv.GenerateID(CONF_SMARTHEAT_ID): cv.use_id(SmartHeat),
            cv.Required(CONF_ADDRESS): _validate_address,
        }
    ),
)


def _final_validate(config):
    info = KNOWN_ADDRESSES[config[CONF_ADDRESS]]

    if CONF_UNIT_OF_MEASUREMENT not in config:
        config[CONF_UNIT_OF_MEASUREMENT] = info["unit"]

    if config[CONF_NAME] == info["name"]["en"]:
        fconf = fv.full_config.get()
        hub_path = fconf.get_path_for_id(config[CONF_SMARTHEAT_ID])[:-1]
        hub_config = fconf.get_config_for_path(hub_path)
        language = hub_config[CONF_LANGUAGE]

        config[CONF_NAME] = info["name"][language]

    return config


FINAL_VALIDATE_SCHEMA = _final_validate


async def to_code(config):
    info = KNOWN_ADDRESSES[config[CONF_ADDRESS]]
    var = await number.new_number(
        config, min_value=info["min_value"], max_value=info["max_value"], step=1
    )
    await cg.register_component(var, config)

    parent = await cg.get_variable(config[CONF_SMARTHEAT_ID])
    cg.add(var.set_parent(parent))
    cg.add(var.set_register_address(info["register_address"]))
    if "states" in info:
        cg.add(var.set_states(info["states"]))

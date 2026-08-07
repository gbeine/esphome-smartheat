import esphome.codegen as cg
from esphome.components import sensor
import esphome.config_validation as cv
from esphome.const import CONF_ADDRESS, CONF_NAME, CONF_UNIT_OF_MEASUREMENT
import esphome.final_validate as fv

from .. import CONF_LANGUAGE, CONF_SMARTHEAT_ID, SmartHeat, smartheat_ns

DEPENDENCIES = ["smartheat"]

SmartHeatSensor = smartheat_ns.class_("SmartHeatSensor", sensor.Sensor, cg.Component)

# Registers hard coded per known address, keyed by BMS address.
# Backed by a holding register (function 03), one 16-bit signed register per
# address. min_value/max_value are the raw register bounds (whatever scale
# the source table used); the register value itself is published as-is (no
# conversion), and scaling to a physical unit is left to the consumer.
KNOWN_ADDRESSES = {
    7: {
        "register_address": 7,
        "name": {
            "en": "Heating: current setpoint",
            "de": "Heizen: aktueller Sollwert",
        },
        "unit": "°C",
        "min_value": -200,
        "max_value": 900,
    },
    8: {
        "register_address": 8,
        "name": {
            "en": "Cooling: current setpoint",
            "de": "Kühlen: aktueller Sollwert",
        },
        "unit": "°C",
        "min_value": -200,
        "max_value": 900,
    },
    9: {
        "register_address": 9,
        "name": {
            "en": "Hot water: current setpoint",
            "de": "Warmwasser: aktueller Sollwert",
        },
        "unit": "°C",
        "min_value": -200,
        "max_value": 900,
    },
    10: {
        "register_address": 10,
        "name": {
            "en": "Current setpoint heating/cooling mode",
            "de": "aktueller Sollwert Heiz- Kuhlmodus",
        },
        "unit": "°C",
        "min_value": -200,
        "max_value": 900,
    },
    11: {
        "register_address": 11,
        "name": {
            "en": "B1: Outdoor temperature",
            "de": "B1: Aussentemperatur",
        },
        "unit": "°C",
        "min_value": -9999,
        "max_value": 9999,
    },
    12: {
        "register_address": 12,
        "name": {
            "en": "B2: Domestic hot water temperature",
            "de": "B2: Trinkwarmwassertemperatur",
        },
        "unit": "°C",
        "min_value": -9999,
        "max_value": 9999,
    },
    13: {
        "register_address": 13,
        "name": {
            "en": "B3: Sink outlet temperature",
            "de": "B3: Temperatur Senke Austritt",
        },
        "unit": "°C",
        "min_value": -9999,
        "max_value": 9999,
    },
    14: {
        "register_address": 14,
        "name": {
            "en": "B4: Sink inlet temperature",
            "de": "B4: Temperatur Senke Eintritt",
        },
        "unit": "°C",
        "min_value": -9999,
        "max_value": 9999,
    },
    15: {
        "register_address": 15,
        "name": {
            "en": "B5: (brine/water) source outlet temperature / (air/water) air inlet temperature",
            "de": "B5: (Sole/Wasser) Temperatur Quelle Austritt / (Luft/Wasser) Lufteintrittstemperatur",
        },
        "unit": "°C",
        "min_value": -9999,
        "max_value": 9999,
    },
    16: {
        "register_address": 16,
        "name": {
            "en": "B6: Hot gas temperature compressor 2",
            "de": "B6: Heißgastemperatur Verdichter 2",
        },
        "unit": "°C",
        "min_value": -9999,
        "max_value": 9999,
    },
    17: {
        "register_address": 17,
        "name": {
            "en": "B7: (brine/water) source inlet / mixer temperature",
            "de": "B7: (Sole/Wasser) Quelleneintritt / Mischer Temperatur",
        },
        "unit": "°C",
        "min_value": -9999,
        "max_value": 9999,
    },
    18: {
        "register_address": 18,
        "name": {
            "en": "B8: Room/buffer storage temperature",
            "de": "B8: Raum-/Pufferspeichertemperatur",
        },
        "unit": "°C",
        "min_value": -9999,
        "max_value": 9999,
    },
    19: {
        "register_address": 19,
        "name": {
            "en": "B9: Hot gas temperature compressor 1",
            "de": "B9: Heisgastemperatur Verdichter 1",
        },
        "unit": "°C",
        "min_value": -9999,
        "max_value": 9999,
    },
    20: {
        "register_address": 20,
        "name": {
            "en": "B10: Suction gas temperature",
            "de": "B10: Sauggastemperatur",
        },
        "unit": "°C",
        "min_value": -9999,
        "max_value": 9999,
    },
    21: {
        "register_address": 21,
        "name": {
            "en": "B11: High pressure",
            "de": "B11: Hochdruck",
        },
        "unit": "bar",
        "min_value": -10,
        "max_value": 999,
    },
    22: {
        "register_address": 22,
        "name": {
            "en": "B11: Condensation temperature",
            "de": "B11: Kondensationstemperatur",
        },
        "unit": "°C",
        "min_value": -9999,
        "max_value": 9999,
    },
    23: {
        "register_address": 23,
        "name": {
            "en": "B12: Low pressure",
            "de": "B12: Niederdruck",
        },
        "unit": "bar",
        "min_value": -10,
        "max_value": 999,
    },
    24: {
        "register_address": 24,
        "name": {
            "en": "B12: Evaporation temperature",
            "de": "B12: Verdampfungstemperatur",
        },
        "unit": "°C",
        "min_value": -9999,
        "max_value": 9999,
    },
    25: {
        "register_address": 25,
        "name": {
            "en": "Superheat setpoint",
            "de": "Ueberhitzung Sollwert",
        },
        "unit": "K",
        "min_value": -720,
        "max_value": 3240,
    },
    26: {
        "register_address": 26,
        "name": {
            "en": "Superheat actual value",
            "de": "Ueberhitzung Istwert",
        },
        "unit": "K",
        "min_value": -720,
        "max_value": 3240,
    },
    27: {
        "register_address": 27,
        "name": {
            "en": "EVD opening in %",
            "de": "Öffnung EVD in %",
        },
        "unit": "%",
        "min_value": 0,
        "max_value": 1000,
    },
    28: {
        "register_address": 28,
        "name": {
            "en": "Y1: Fan / brine pump; condenser pump; mixer",
            "de": "Y1: Lüfter / Solepumpe; Kondensatorpumpe; Mischer",
        },
        "unit": "V",
        "min_value": 0,
        "max_value": 1000,
    },
    29: {
        "register_address": 29,
        "name": {
            "en": "Y2: Fan / brine pump; condenser pump; mixer",
            "de": "Y2: Lüfter / Solepumpe; Kondensatorpumpe; Mischer",
        },
        "unit": "V",
        "min_value": 0,
        "max_value": 1000,
    },
    30: {
        "register_address": 30,
        "name": {
            "en": "Y3: Fan / brine pump; condenser pump; mixer",
            "de": "Y3: Lüfter / Solepumpe; Kondensatorpumpe; Mischer",
        },
        "unit": "V",
        "min_value": 0,
        "max_value": 1000,
    },
    31: {
        "register_address": 31,
        "name": {
            "en": "Y4: Fan / brine pump; condenser pump; mixer",
            "de": "Y4: Lüfter / Solepumpe; Kondensatorpumpe; Mischer",
        },
        "unit": "V",
        "min_value": 0,
        "max_value": 1000,
    },
    32: {
        "register_address": 32,
        "name": {
            "en": "Demand 0-100%",
            "de": "Anforderung 0-100%",
        },
        "unit": "%",
        "min_value": 0,
        "max_value": 1000,
    },
    33: {
        "register_address": 33,
        "name": {
            "en": "Power 0-100%",
            "de": "Leistung 0-100%",
        },
        "unit": "%",
        "min_value": 0,
        "max_value": 1000,
    },
    34: {
        "register_address": 34,
        "name": {
            "en": "Rotor speed scaled 0%-100%",
            "de": "Rotorgeschwindigkeit skaliert 0% - 100%",
        },
        "unit": "%",
        "min_value": 0,
        "max_value": 999,
    },
    35: {
        "register_address": 35,
        "name": {
            "en": "Rotor speed (revolutions per second)",
            "de": "Rotorgeschwindigkeit (Umdrehungen pro Sekunde)",
        },
        "unit": "rps",
        "min_value": 0,
        "max_value": 9999,
    },
    36: {
        "register_address": 36,
        "name": {
            "en": "Motor current",
            "de": "Motor Strom Inverter",
        },
        "unit": "A",
        "min_value": 0,
        "max_value": 999,
    },
    37: {
        "register_address": 37,
        "name": {
            "en": "Source spread actual value",
            "de": "Spreizung Quelle Istwert",
        },
        "unit": "K",
        "min_value": 0,
        "max_value": 999,
    },
    38: {
        "register_address": 38,
        "name": {
            "en": "Sink spread actual value",
            "de": "Spreizung Senke Istwert",
        },
        "unit": "K",
        "min_value": 0,
        "max_value": 999,
    },
    39: {
        "register_address": 39,
        "name": {
            "en": "B1: Displayed in fault history",
            "de": "B1: Anzeige in Fehlerhistorie",
        },
        "unit": "°C",
        "min_value": -9999,
        "max_value": 9999,
    },
    40: {
        "register_address": 40,
        "name": {
            "en": "B2: Displayed in fault history",
            "de": "B2: Anzeige in Fehlerhistorie",
        },
        "unit": "°C",
        "min_value": -9999,
        "max_value": 9999,
    },
    41: {
        "register_address": 41,
        "name": {
            "en": "B3: Displayed in fault history",
            "de": "B3: Anzeige in Fehlerhistorie",
        },
        "unit": "°C",
        "min_value": -9999,
        "max_value": 9999,
    },
    42: {
        "register_address": 42,
        "name": {
            "en": "B4: Displayed in fault history",
            "de": "B4: Anzeige in Fehlerhistorie",
        },
        "unit": "°C",
        "min_value": -9999,
        "max_value": 9999,
    },
    43: {
        "register_address": 43,
        "name": {
            "en": "B5: Displayed in fault history",
            "de": "B5: Anzeige in Fehlerhistorie",
        },
        "unit": "°C",
        "min_value": -9999,
        "max_value": 9999,
    },
    44: {
        "register_address": 44,
        "name": {
            "en": "B6: Displayed in fault history",
            "de": "B6: Anzeige in Fehlerhistorie",
        },
        "unit": "°C",
        "min_value": -9999,
        "max_value": 9999,
    },
    45: {
        "register_address": 45,
        "name": {
            "en": "B7: Displayed in fault history",
            "de": "B7: Anzeige in Fehlerhistorie",
        },
        "unit": "°C",
        "min_value": -9999,
        "max_value": 9999,
    },
    46: {
        "register_address": 46,
        "name": {
            "en": "B8: Displayed in fault history",
            "de": "B8: Anzeige in Fehlerhistorie",
        },
        "unit": "°C",
        "min_value": -9999,
        "max_value": 9999,
    },
    47: {
        "register_address": 47,
        "name": {
            "en": "B9: Displayed in fault history",
            "de": "B9: Anzeige in Fehlerhistorie",
        },
        "unit": "°C",
        "min_value": -9999,
        "max_value": 9999,
    },
    48: {
        "register_address": 48,
        "name": {
            "en": "B10: Displayed in fault history",
            "de": "B10: Anzeige in Fehlerhistorie",
        },
        "unit": "°C",
        "min_value": -9999,
        "max_value": 9999,
    },
    49: {
        "register_address": 49,
        "name": {
            "en": "B11: Displayed in fault history",
            "de": "B11: Anzeige in Fehlerhistorie",
        },
        "unit": "°C",
        "min_value": -9999,
        "max_value": 9999,
    },
    50: {
        "register_address": 50,
        "name": {
            "en": "B12: Displayed in fault history",
            "de": "B12: Anzeige in Fehlerhistorie",
        },
        "unit": "°C",
        "min_value": -9999,
        "max_value": 9999,
    },
    51: {
        "register_address": 51,
        "name": {
            "en": "Current setpoint history",
            "de": "aktueller Sollwert Historie",
        },
        "unit": "°C",
        "min_value": -200,
        "max_value": 900,
    },
    52: {
        "register_address": 52,
        "name": {
            "en": "Power 0-100% history",
            "de": "Leistung 0-100% Historie",
        },
        "unit": "%",
        "min_value": 0,
        "max_value": 1000,
    },
    53: {
        "register_address": 53,
        "name": {
            "en": "Speed demand [0.0%-100.0%] history",
            "de": "Gschw. Anforderung [ 0.0% - 100.0%] Historie",
        },
        "unit": "%",
        "min_value": 0,
        "max_value": 1000,
    },
    54: {
        "register_address": 54,
        "name": {
            "en": "Rotor speed scaled 0%-100% history",
            "de": "Rotorgeschwindigkeit skaliert 0% - 100% Historie",
        },
        "unit": "%",
        "min_value": 0,
        "max_value": 1000,
    },
    55: {
        "register_address": 55,
        "name": {
            "en": "Rotor speed (revolutions per second) history",
            "de": "Rotorgeschwindigkeit (Umdrehungen pro Sekunde) Historie",
        },
        "unit": "rps",
        "min_value": 0,
        "max_value": 1300,
    },
    56: {
        "register_address": 56,
        "name": {
            "en": "Motor current history",
            "de": "Motorstrom Historie",
        },
        "unit": "A",
        "min_value": 0,
        "max_value": 999,
    },
    60: {
        "register_address": 60,
        "name": {
            "en": "Power consumption",
            "de": "Leistungsaufnahme",
        },
        "unit": "W",
        "min_value": 0,
        "max_value": 9999,
    },
    61: {
        "register_address": 61,
        "name": {
            "en": "Power output",
            "de": "Leistungsabgabe",
        },
        "unit": "W",
        "min_value": 0,
        "max_value": 9999,
    },
    62: {
        "register_address": 62,
        "name": {
            "en": "COP",
            "de": "COP",
        },
        "unit": "",
        "min_value": 0,
        "max_value": 999,
    },
    65: {
        "register_address": 65,
        "name": {
            "en": "Calculated heating setpoint mixer internal or mixer board mixer 1",
            "de": "errechneter Heizsollwert Mischer intern oder Mischerboard Mischer 1",
        },
        "unit": "°C",
        "min_value": 70,
        "max_value": 900,
    },
    68: {
        "register_address": 68,
        "name": {
            "en": "Calculated cooling setpoint mixer internal or mixer board mixer 1",
            "de": "errechneter Kühlsollwert Mischer intern oder Mischerboard Mischer 1",
        },
        "unit": "°C",
        "min_value": 70,
        "max_value": 900,
    },
    69: {
        "register_address": 69,
        "name": {
            "en": "Setpoint mixer position for mixer internal or mixer board mixer 1",
            "de": "Sollwert Mischerstellung für Mischer intern oder Mischerboard Mischer 1",
        },
        "unit": "%",
        "min_value": 0,
        "max_value": 1000,
    },
    70: {
        "register_address": 70,
        "name": {
            "en": "Actual mixer position mixer board mixer 1",
            "de": "Istwert Mischerstellung Mischerboard Mischer 1",
        },
        "unit": "%",
        "min_value": 0,
        "max_value": 1000,
    },
    71: {
        "register_address": 71,
        "name": {
            "en": "Flow temperature mixing circuit 1",
            "de": "Vorlauftemperatur Mischkreis 1",
        },
        "unit": "°C",
        "min_value": -200,
        "max_value": 1050,
    },
    74: {
        "register_address": 74,
        "name": {
            "en": "Calculated heating setpoint mixer board mixer 2",
            "de": "errechneter Heizsollwert Mischerboard Mischer 2",
        },
        "unit": "°C",
        "min_value": 70,
        "max_value": 900,
    },
    77: {
        "register_address": 77,
        "name": {
            "en": "Calculated cooling setpoint mixer board mixer 2",
            "de": "errechneter Kühlsollwert Mischerboard Mischer 2",
        },
        "unit": "°C",
        "min_value": 70,
        "max_value": 900,
    },
    78: {
        "register_address": 78,
        "name": {
            "en": "Setpoint mixer position mixer board mixer 2",
            "de": "Sollwert Mischerstellung Mischerboard Mischer 2",
        },
        "unit": "%",
        "min_value": 0,
        "max_value": 1000,
    },
    79: {
        "register_address": 79,
        "name": {
            "en": "Actual mixer position mixer board mixer 2",
            "de": "Istwert Mischerstellung Mischerboard Mischer 2",
        },
        "unit": "%",
        "min_value": 0,
        "max_value": 1000,
    },
    80: {
        "register_address": 80,
        "name": {
            "en": "Flow temperature mixing circuit 2",
            "de": "Vorlauftemperatur Mischkreis 2",
        },
        "unit": "°C",
        "min_value": -200,
        "max_value": 1050,
    },
    83: {
        "register_address": 83,
        "name": {
            "en": "Calculated heating setpoint mixer board mixer 3",
            "de": "errechneter Heizsollwert Mischerboard Mischer 3",
        },
        "unit": "°C",
        "min_value": 70,
        "max_value": 900,
    },
    86: {
        "register_address": 86,
        "name": {
            "en": "Calculated cooling setpoint mixer board mixer 3",
            "de": "errechneter Kühlsollwert Mischerboard Mischer 3",
        },
        "unit": "°C",
        "min_value": 70,
        "max_value": 900,
    },
    87: {
        "register_address": 87,
        "name": {
            "en": "Setpoint mixer position mixer board mixer 3",
            "de": "Sollwert Mischerstellung Mischerboard Mischer 3",
        },
        "unit": "%",
        "min_value": 0,
        "max_value": 1000,
    },
    88: {
        "register_address": 88,
        "name": {
            "en": "Actual mixer position mixer board mixer 3",
            "de": "Istwert Mischerstellung Mischerboard Mischer 3",
        },
        "unit": "%",
        "min_value": 0,
        "max_value": 1000,
    },
    89: {
        "register_address": 89,
        "name": {
            "en": "Flow temperature mixing circuit 3",
            "de": "Vorlauftemperatur Mischkreis 3",
        },
        "unit": "°C",
        "min_value": -200,
        "max_value": 1050,
    },
    92: {
        "register_address": 92,
        "name": {
            "en": "Calculated heating setpoint mixer board mixer 4",
            "de": "errechneter Heizsollwert Mischerboard Mischer 4",
        },
        "unit": "°C",
        "min_value": 70,
        "max_value": 900,
    },
    95: {
        "register_address": 95,
        "name": {
            "en": "Calculated cooling setpoint mixer board mixer 4",
            "de": "errechneter Kühlsollwert Mischerboard Mischer 4",
        },
        "unit": "°C",
        "min_value": 70,
        "max_value": 900,
    },
    96: {
        "register_address": 96,
        "name": {
            "en": "Setpoint mixer position mixer board mixer 4",
            "de": "Sollwert Mischerstellung Mischerboard Mischer 4",
        },
        "unit": "%",
        "min_value": 0,
        "max_value": 1000,
    },
    97: {
        "register_address": 97,
        "name": {
            "en": "Actual mixer position mixer board mixer 4",
            "de": "Istwert Mischerstellung Mischerboard Mischer 4",
        },
        "unit": "%",
        "min_value": 0,
        "max_value": 1000,
    },
    98: {
        "register_address": 98,
        "name": {
            "en": "Flow temperature mixing circuit 4",
            "de": "Vorlauftemperatur Mischkreis 4",
        },
        "unit": "°C",
        "min_value": -200,
        "max_value": 1050,
    },
    # Integer sensors: unit "" and states are used verbatim (no scaling); states, when
    # present, are the only accepted raw register values.
    211: {
        "register_address": 211,
        "name": {
            "en": "Current operating status",
            "de": "Aktueller Betriebsstatus",
        },
        "unit": "",
        "min_value": 0,
        "max_value": 21,
        "states": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 18, 19, 21],
    },
    212: {
        "register_address": 212,
        "name": {
            "en": "Time: hour",
            "de": "Uhrzeit : Stunde",
        },
        "unit": "h",
        "min_value": 0,
        "max_value": 23,
    },
    213: {
        "register_address": 213,
        "name": {
            "en": "Time: minute",
            "de": "Uhrzeit : Minute",
        },
        "unit": "",
        "min_value": 0,
        "max_value": 59,
    },
    214: {
        "register_address": 214,
        "name": {
            "en": "Time: day",
            "de": "Uhrzeit : Tag",
        },
        "unit": "",
        "min_value": 1,
        "max_value": 31,
    },
    215: {
        "register_address": 215,
        "name": {
            "en": "Time: month",
            "de": "Uhrzeit : Monat",
        },
        "unit": "",
        "min_value": 1,
        "max_value": 12,
    },
    216: {
        "register_address": 216,
        "name": {
            "en": "Time: year",
            "de": "Uhrzeit : Jahr",
        },
        "unit": "",
        "min_value": 0,
        "max_value": 99,
    },
    217: {
        "register_address": 217,
        "name": {
            "en": "Operating hours x10 generator 1",
            "de": "Betriebsstunden x10 Erzeuger 1",
        },
        "unit": "h",
        "min_value": 0,
        "max_value": 32767,
    },
    218: {
        "register_address": 218,
        "name": {
            "en": "Operating hours x1 generator 1",
            "de": "Betriebsstunden x1 Erzeuger 1",
        },
        "unit": "h",
        "min_value": 0,
        "max_value": 9,
    },
    219: {
        "register_address": 219,
        "name": {
            "en": "Switching cycles x10 generator 1",
            "de": "Schaltungen x10 Erzeuger 1",
        },
        "unit": "Starts",
        "min_value": 0,
        "max_value": 32767,
    },
    220: {
        "register_address": 220,
        "name": {
            "en": "Switching cycles x1 generator 1",
            "de": "Schaltungen x1 Erzeuger 1",
        },
        "unit": "Starts",
        "min_value": 0,
        "max_value": 9,
    },
    221: {
        "register_address": 221,
        "name": {
            "en": "Operating hours x10 generator 2",
            "de": "Betriebsstunden x10 Erzeuger 2",
        },
        "unit": "h",
        "min_value": 0,
        "max_value": 32767,
    },
    222: {
        "register_address": 222,
        "name": {
            "en": "Operating hours x1 generator 2",
            "de": "Betriebsstunden x1 Erzeuger 2",
        },
        "unit": "h",
        "min_value": 0,
        "max_value": 9,
    },
    223: {
        "register_address": 223,
        "name": {
            "en": "Switching cycles x10 generator 2",
            "de": "Schaltungen x10 Erzeuger 2",
        },
        "unit": "Starts",
        "min_value": 0,
        "max_value": 32767,
    },
    224: {
        "register_address": 224,
        "name": {
            "en": "Switching cycles x1 generator 2",
            "de": "Schaltungen x1 Erzeuger 2",
        },
        "unit": "Starts",
        "min_value": 0,
        "max_value": 9,
    },
    225: {
        "register_address": 225,
        "name": {
            "en": "Operating hours x10 generator 3",
            "de": "Betriebsstunden x10 Erzeuger 3",
        },
        "unit": "h",
        "min_value": 0,
        "max_value": 32767,
    },
    226: {
        "register_address": 226,
        "name": {
            "en": "Operating hours x1 generator 3",
            "de": "Betriebsstunden x1 Erzeuger 3",
        },
        "unit": "h",
        "min_value": 0,
        "max_value": 9,
    },
    227: {
        "register_address": 227,
        "name": {
            "en": "Switching cycles x10 generator 3",
            "de": "Schaltungen x10 Erzeuger 3",
        },
        "unit": "Starts",
        "min_value": 0,
        "max_value": 32767,
    },
    228: {
        "register_address": 228,
        "name": {
            "en": "Switching cycles x1 generator 3",
            "de": "Schaltungen x1 Erzeuger 3",
        },
        "unit": "Starts",
        "min_value": 0,
        "max_value": 9,
    },
    229: {
        "register_address": 229,
        "name": {
            "en": "Operating hours x10 generator 4",
            "de": "Betriebsstunden x10 Erzeuger 4",
        },
        "unit": "h",
        "min_value": 0,
        "max_value": 32767,
    },
    230: {
        "register_address": 230,
        "name": {
            "en": "Operating hours x1 generator 4",
            "de": "Betriebsstunden x1 Erzeuger 4",
        },
        "unit": "h",
        "min_value": 0,
        "max_value": 9,
    },
    231: {
        "register_address": 231,
        "name": {
            "en": "Switching cycles x10 generator 4",
            "de": "Schaltungen x10 Erzeuger 4",
        },
        "unit": "Starts",
        "min_value": 0,
        "max_value": 32767,
    },
    232: {
        "register_address": 232,
        "name": {
            "en": "Switching cycles x1 generator 4",
            "de": "Schaltungen x1 Erzeuger 4",
        },
        "unit": "Starts",
        "min_value": 0,
        "max_value": 9,
    },
    233: {
        "register_address": 233,
        "name": {
            "en": "Operating hours x10 generator inverter",
            "de": "Betriebsstunden x10 Erzeuger Inverter",
        },
        "unit": "h",
        "min_value": 0,
        "max_value": 32767,
    },
    234: {
        "register_address": 234,
        "name": {
            "en": "Operating hours x1 generator inverter",
            "de": "Betriebsstunden x1 Erzeuger Inverter",
        },
        "unit": "h",
        "min_value": 0,
        "max_value": 9,
    },
    235: {
        "register_address": 235,
        "name": {
            "en": "Switching cycles x10 generator inverter",
            "de": "Schaltungen x10 Erzeuger Inverter",
        },
        "unit": "Starts",
        "min_value": 0,
        "max_value": 32767,
    },
    236: {
        "register_address": 236,
        "name": {
            "en": "Switching cycles x1 generator inverter",
            "de": "Schaltungen x1 Erzeuger Inverter",
        },
        "unit": "Starts",
        "min_value": 0,
        "max_value": 9,
    },
    237: {
        "register_address": 237,
        "name": {
            "en": "Operating hours x10 auxiliary generator",
            "de": "Betriebsstunden x10 Zusatzerzeuger",
        },
        "unit": "h",
        "min_value": 0,
        "max_value": 32767,
    },
    238: {
        "register_address": 238,
        "name": {
            "en": "Operating hours x1 auxiliary generator",
            "de": "Betriebsstunden x1 Zusatzerzeuger",
        },
        "unit": "h",
        "min_value": 0,
        "max_value": 9,
    },
    239: {
        "register_address": 239,
        "name": {
            "en": "Switching cycles x10 auxiliary generator",
            "de": "Schaltungen x10 Zusatzerzeuger",
        },
        "unit": "Starts",
        "min_value": 0,
        "max_value": 32767,
    },
    240: {
        "register_address": 240,
        "name": {
            "en": "Switching cycles x1 auxiliary generator",
            "de": "Schaltungen x1 Zusatzerzeuger",
        },
        "unit": "Starts",
        "min_value": 0,
        "max_value": 9,
    },
    241: {
        "register_address": 241,
        "name": {
            "en": "Generator sequence",
            "de": "Erzeugerfolge",
        },
        "unit": "",
        "min_value": 1,
        "max_value": 5,
    },
    242: {
        "register_address": 242,
        "name": {
            "en": "Generator 1: status",
            "de": "Erzeuger1: Status",
        },
        "unit": "",
        "min_value": 0,
        "max_value": 6,
        "states": [0, 1, 2, 3, 4, 5, 6],
    },
    243: {
        "register_address": 243,
        "name": {
            "en": "V1 countdown lockout time",
            "de": "V1 Countdown Sperrzeit",
        },
        "unit": "Minuten",
        "min_value": 0,
        "max_value": 999,
    },
    244: {
        "register_address": 244,
        "name": {
            "en": "V1 countdown minimum runtime",
            "de": "V1_Countdown_Laufzeit_min",
        },
        "unit": "Minuten",
        "min_value": 0,
        "max_value": 999,
    },
    245: {
        "register_address": 245,
        "name": {
            "en": "V1 countdown wait time",
            "de": "V1_Countdown_Wartezeit",
        },
        "unit": "Minuten",
        "min_value": 0,
        "max_value": 999,
    },
    246: {
        "register_address": 246,
        "name": {
            "en": "Generator 2: status",
            "de": "Erzeuger2_Status",
        },
        "unit": "",
        "min_value": 0,
        "max_value": 6,
        "states": [0, 1, 2, 3, 4, 5, 6],
    },
    247: {
        "register_address": 247,
        "name": {
            "en": "V2 countdown lockout time",
            "de": "V2_Countdown_Sperrzeit",
        },
        "unit": "Minuten",
        "min_value": 0,
        "max_value": 999,
    },
    248: {
        "register_address": 248,
        "name": {
            "en": "V2 countdown minimum runtime",
            "de": "V2_Countdown_Laufzeit_min",
        },
        "unit": "Minuten",
        "min_value": 0,
        "max_value": 999,
    },
    249: {
        "register_address": 249,
        "name": {
            "en": "V2 countdown wait time",
            "de": "V2_Countdown_Wartezeit",
        },
        "unit": "Minuten",
        "min_value": 0,
        "max_value": 999,
    },
    250: {
        "register_address": 250,
        "name": {
            "en": "Generator 3: status",
            "de": "Erzeuger3_Status",
        },
        "unit": "",
        "min_value": 0,
        "max_value": 6,
        "states": [0, 1, 2, 3, 4, 5, 6],
    },
    251: {
        "register_address": 251,
        "name": {
            "en": "V3 countdown lockout time",
            "de": "V3_Countdown_Sperrzeit",
        },
        "unit": "Minuten",
        "min_value": 0,
        "max_value": 999,
    },
    252: {
        "register_address": 252,
        "name": {
            "en": "V3 countdown minimum runtime",
            "de": "V3_Countdown_Laufzeit_min",
        },
        "unit": "Minuten",
        "min_value": 0,
        "max_value": 999,
    },
    253: {
        "register_address": 253,
        "name": {
            "en": "V3 countdown wait time",
            "de": "V3_Countdown_Wartezeit",
        },
        "unit": "Minuten",
        "min_value": 0,
        "max_value": 999,
    },
    254: {
        "register_address": 254,
        "name": {
            "en": "Generator 4: status",
            "de": "Erzeuger4: Status",
        },
        "unit": "",
        "min_value": 0,
        "max_value": 6,
        "states": [0, 1, 2, 3, 4, 5, 6],
    },
    255: {
        "register_address": 255,
        "name": {
            "en": "V4 countdown lockout time",
            "de": "V4_Countdown_Sperrzeit",
        },
        "unit": "Minuten",
        "min_value": 0,
        "max_value": 999,
    },
    256: {
        "register_address": 256,
        "name": {
            "en": "V4 countdown minimum runtime",
            "de": "V4_Countdown_Laufzeit_min",
        },
        "unit": "Minuten",
        "min_value": 0,
        "max_value": 999,
    },
    257: {
        "register_address": 257,
        "name": {
            "en": "V4 countdown wait time",
            "de": "V4_Countdown_Wartezeit",
        },
        "unit": "Minuten",
        "min_value": 0,
        "max_value": 999,
    },
    258: {
        "register_address": 258,
        "name": {
            "en": "Generator inverter: status",
            "de": "Erzeuger Inverter: Status",
        },
        "unit": "",
        "min_value": 0,
        "max_value": 10,
        "states": [0, 1, 2, 3, 4, 5, 6],
    },
    259: {
        "register_address": 259,
        "name": {
            "en": "Auxiliary generator: status",
            "de": "ErzeugerZ_Status",
        },
        "unit": "",
        "min_value": 0,
        "max_value": 10,
        "states": [0, 1, 2, 3, 4, 5, 6],
    },
    260: {
        "register_address": 260,
        "name": {
            "en": "Auxiliary heater countdown lockout time",
            "de": "ZH_Countdown_Sperrzeit",
        },
        "unit": "Minuten",
        "min_value": 0,
        "max_value": 999,
    },
    261: {
        "register_address": 261,
        "name": {
            "en": "Auxiliary heater countdown minimum runtime",
            "de": "ZH_Countdown_Laufzeit_min",
        },
        "unit": "Minuten",
        "min_value": 0,
        "max_value": 999,
    },
    263: {
        "register_address": 263,
        "name": {
            "en": "Last message in history",
            "de": "letzte Meldung in der Historie",
        },
        "unit": "",
        "min_value": 0,
        "max_value": 32767,
    },
    264: {
        "register_address": 264,
        "name": {
            "en": "Number of messages in history",
            "de": "Anzahl Meldung in der Historie",
        },
        "unit": "",
        "min_value": 0,
        "max_value": 32767,
    },
    266: {
        "register_address": 266,
        "name": {
            "en": "Hour of fault in history",
            "de": "Stunde des Fehlers in der Historie",
        },
        "unit": "",
        "min_value": 0,
        "max_value": 99,
    },
    267: {
        "register_address": 267,
        "name": {
            "en": "Minute of fault in history",
            "de": "Minute des Fehlers in der Historie",
        },
        "unit": "",
        "min_value": 0,
        "max_value": 99,
    },
    268: {
        "register_address": 268,
        "name": {
            "en": "Day of fault in history",
            "de": "Tag des Fehlers in der Historie",
        },
        "unit": "",
        "min_value": 0,
        "max_value": 99,
    },
    269: {
        "register_address": 269,
        "name": {
            "en": "Month of fault in history",
            "de": "Monat des Fehlers in der Historie",
        },
        "unit": "",
        "min_value": 0,
        "max_value": 99,
    },
    270: {
        "register_address": 270,
        "name": {
            "en": "Year of fault in history",
            "de": "Jahr des Fehlers in der Historie",
        },
        "unit": "",
        "min_value": 0,
        "max_value": 99,
    },
    271: {
        "register_address": 271,
        "name": {
            "en": "Fault type in history",
            "de": "Fehlerart in der Historie",
        },
        "unit": "",
        "min_value": 0,
        "max_value": 999,
    },
    272: {
        "register_address": 272,
        "name": {
            "en": "Current operating status history",
            "de": "Aktueller Betriebsstatus Historie",
        },
        "unit": "",
        "min_value": 0,
        "max_value": 21,
        "states": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 18, 19, 21],
    },
    273: {
        "register_address": 273,
        "name": {
            "en": "Generator 1: status history",
            "de": "Erzeuger1: Status Historie",
        },
        "unit": "",
        "min_value": 0,
        "max_value": 6,
        "states": [0, 1, 2, 3, 4, 5, 6],
    },
    274: {
        "register_address": 274,
        "name": {
            "en": "Generator 2: status history",
            "de": "Erzeuger2: Status Historie",
        },
        "unit": "",
        "min_value": 0,
        "max_value": 6,
        "states": [0, 1, 2, 3, 4, 5, 6],
    },
    275: {
        "register_address": 275,
        "name": {
            "en": "Generator 3: status history",
            "de": "Erzeuger3: Status Historie",
        },
        "unit": "",
        "min_value": 0,
        "max_value": 6,
        "states": [0, 1, 2, 3, 4, 5, 6],
    },
    276: {
        "register_address": 276,
        "name": {
            "en": "Generator 4: status history",
            "de": "Erzeuger4: Status Historie",
        },
        "unit": "",
        "min_value": 0,
        "max_value": 6,
        "states": [0, 1, 2, 3, 4, 5, 6],
    },
    277: {
        "register_address": 277,
        "name": {
            "en": "Generator inverter: status history",
            "de": "Erzeuger Inverter: Status Historie",
        },
        "unit": "",
        "min_value": 0,
        "max_value": 6,
    },
    278: {
        "register_address": 278,
        "name": {
            "en": "Inverter temperature history",
            "de": "Inverter Temperatur Historie",
        },
        "unit": "°C",
        "min_value": -200,
        "max_value": 2000,
    },
    279: {
        "register_address": 279,
        "name": {
            "en": "Motor voltage history",
            "de": "Motorspannung Historie",
        },
        "unit": "V",
        "min_value": 0,
        "max_value": 999,
    },
    280: {
        "register_address": 280,
        "name": {
            "en": "Compressor runtime history",
            "de": "Verdichterlaufzeit Historie",
        },
        "unit": "s",
        "min_value": 0,
        "max_value": 32000,
    },
    281: {
        "register_address": 281,
        "name": {
            "en": "Inverter state in history",
            "de": "Inverterzustand in der Historie",
        },
        "unit": "",
        "min_value": 0,
        "max_value": 19,
        "states": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19],
    },
    282: {
        "register_address": 282,
        "name": {
            "en": "Auxiliary heater: status history",
            "de": "Zusatzheizung: Status Historie",
        },
        "unit": "",
        "min_value": 0,
        "max_value": 10,
        "states": [0, 1, 2, 3, 4, 5, 6],
    },
    283: {
        "register_address": 283,
        "name": {
            "en": "Defrost status",
            "de": "Status Abtauung",
        },
        "unit": "",
        "min_value": 0,
        "max_value": 8,
        "states": [0, 1, 2, 3, 4, 5, 6, 7, 8],
    },
    284: {
        "register_address": 284,
        "name": {
            "en": "Countdown lockout time",
            "de": "Countown Sperrzeit",
        },
        "unit": "Minuten",
        "min_value": 0,
        "max_value": 999,
    },
}


def _validate_address(value):
    value = cv.positive_int(value)
    if value not in KNOWN_ADDRESSES:
        raise cv.Invalid(f"address {value} is not a known SmartHeat sensor address")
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
    sensor.sensor_schema(SmartHeatSensor).extend(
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
    var = await sensor.new_sensor(config)
    await cg.register_component(var, config)

    parent = await cg.get_variable(config[CONF_SMARTHEAT_ID])
    cg.add(var.set_parent(parent))

    info = KNOWN_ADDRESSES[config[CONF_ADDRESS]]
    cg.add(var.set_register_address(info["register_address"]))
    cg.add(var.set_min_value(info["min_value"]))
    cg.add(var.set_max_value(info["max_value"]))
    if "states" in info:
        cg.add(var.set_states(info["states"]))

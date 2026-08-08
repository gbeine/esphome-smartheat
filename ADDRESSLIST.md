## Configuration overview

### Digital addresses

| ModbusRTU | Description_DE                            | Description_EN                             | Direction |
|-----------|-------------------------------------------|--------------------------------------------|-----------|
| 1         | DI1: ND&HD in Reihe                       | DI1: LP & HP in series                     | R         |
| 2         | DI2: Strömungsüberwachung Quelle          | DI2: Flow monitoring source                | R         |
| 3         | DI3: Strömung Senke                       | DI3: Flow monitoring sink                  | R         |
| 4         | DI4: Zusatzheizung                        | DI4: Auxiliary heater                      | R         |
| 5         | DI5: Verdichter Überlast                  | DI5: Compressor overload                   | R         |
| 6         | DI6: Aktorüberwachung                     | DI6: Actuator monitoring                   | R         |
| 7         | DI7: Thermostat extern / Meldung Leckage  | DI7: External thermostat / leakage alarm   | R         |
| 8         | DI8: Fern Ein/Aus                         | DI8: Remote On/Off                         | R         |
| 9         | DI9: Smartgrid1 / Heizen                  | DI9: Smart grid 1 / heating                | R         |
| 10        | DI10: Smartgrid2 / Kühlen                 | DI10: Smart grid 2 / cooling               | R         |
| 11        | NO1: Quellenanforderung                   | NO1: Source request                        | R         |
| 12        | NO2: Heizanforderung                      | NO2: Heating request                       | R         |
| 13        | NO3: Warmwasseranforderung                | NO3: Hot water request                     | R         |
| 14        | NO4: Kühl-Heiz-kontakt                    | NO4: Cooling/heating contact               | R         |
| 15        | NO5: 4Wege Ventil                         | NO5: 4-way valve                           | R         |
| 16        | NO6: Zusatzheizung                        | NO6: Auxiliary heater                      | R         |
| 17        | NO7: Sammelstörmeldung                    | NO7: Collective fault alarm                | R         |
| 18        | NO8: Betriebmeldung oder Ladepumpe        | NO8: Operation signal or charge pump       | R         |
| 19        | NO9: Erzeuger1                            | NO9: Generator 1                           | R         |
| 20        | NO10: Erzeuger2                           | NO10: Generator 2                          | R         |
| 21        | NO11: Erzeuger3 / EVI Ventil Verdichter 1 | NO11: Generator 3 / EVI valve compressor 1 | R         |
| 22        | NO12: Erzeuger4 / EVI Ventil Verdichter 2 | NO12: Generator 4 / EVI valve compressor 2 | R         |
| 23        | Heizen: mit Absenkwert                    | Heating: with setback value                | R         |
| 24        | Kühlen: mit Absenkwert                    | Cooling: with setback value                | R         |
| 25        | Warmwasser: mit Absenkwert                | Hot water: with setback value              | R         |
| 26        | Modbus Check Trigger                      | Modbus check trigger                       | R/W       |
| 27        | Fehlerreset über Fernwartung              | Fault reset via remote maintenance         | R/W       |
| 28        | System: ausgeschaltet                     | System: switched off                       | R         |
| 29        | naechster History Eintrag                 | Next history entry                         | R/W       |
| 30        | vorherigerer History Eintrag              | Previous history entry                     | R/W       |
| 31        | Status Mischerboard Mischer 1 Pumpe       | Status mixer board mixer 1 pump            | R         |
| 32        | Status Mischerboard Mischer 2 Pumpe       | Status mixer board mixer 2 pump            | R         |
| 33        | Status Mischerboard Mischer 3 Pumpe       | Status mixer board mixer 3 pump            | R         |
| 34        | Status Mischerboard Mischer 4 Pumpe       | Status mixer board mixer 4 pump            | R         |

### Analog addresses

| ModbusRTU | Description_DE                                                                           | Description_EN                                                                  | Unit | Min    | Max   | Direction |
|-----------|------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------|------|--------|-------|-----------|
| 1         | Heizen: Sollwert                                                                         | Heating: setpoint                                                               | °C   | -20.0  | 90.0  | R/W       |
| 2         | Kühlen: Sollwert                                                                         | Cooling: setpoint                                                               | °C   | -20.0  | 90.0  | R/W       |
| 3         | Warmwasser: Sollwert                                                                     | Hot water: setpoint                                                             | °C   | -20.0  | 90.0  | R/W       |
| 4         | Heizen: Sollwert Absenkmodus                                                             | Heating: setback mode setpoint                                                  | °C   | -20.0  | 90.0  | R/W       |
| 5         | Kühlen: Sollwert Absenkmodus                                                             | Cooling: setback mode setpoint                                                  | °C   | -20.0  | 90.0  | R/W       |
| 6         | Warmwasser: Sollwert Absenkmodus                                                         | Hot water: setback mode setpoint                                                | °C   | -20.0  | 90.0  | R/W       |
| 7         | Heizen: aktueller Sollwert                                                               | Heating: current setpoint                                                       | °C   | -20.0  | 90.0  | R         |
| 8         | Kühlen: aktueller Sollwert                                                               | Cooling: current setpoint                                                       | °C   | -20.0  | 90.0  | R         |
| 9         | Warmwasser: aktueller Sollwert                                                           | Hot water: current setpoint                                                     | °C   | -20.0  | 90.0  | R         |
| 10        | aktueller Sollwert Heiz- Kühlmodus                                                       | Current setpoint heating/cooling mode                                           | °C   | -20.0  | 90.0  | R         |
| 11        | B1: Aussentemperatur                                                                     | B1: Outdoor temperature                                                         | °C   | -999.9 | 999.9 | R         |
| 12        | B2: Trinkwarmwassertemperatur                                                            | B2: Domestic hot water temperature                                              | °C   | -999.9 | 999.9 | R         |
| 13        | B3: Temperatur Senke Austritt                                                            | B3: Sink outlet temperature                                                     | °C   | -999.9 | 999.9 | R         |
| 14        | B4: Temperatur Senke Eintritt                                                            | B4: Sink inlet temperature                                                      | °C   | -999.9 | 999.9 | R         |
| 15        | B5: (Sole/Wasser) Temperatur Quelle Austritt / B5: (Luft/Wasser) Lufteintrittstemperatur | B5: (brine/water) source outlet temperature / (air/water) air inlet temperature | °C   | -999.9 | 999.9 | R         |
| 16        | B6: Heißgastemperatur Verdichter 2                                                       | B6: Hot gas temperature compressor 2                                            | °C   | -999.9 | 999.9 | R         |
| 17        | B7: (Sole/Wasser) Quelleneintritt / B7: Mischer Temperatur                               | B7: (brine/water) source inlet / mixer temperature                              | °C   | -999.9 | 999.9 | R         |
| 18        | B8: Raum-/Pufferspeichertemperatur                                                       | B8: Room/buffer storage temperature                                             | °C   | -999.9 | 999.9 | R         |
| 19        | B9: Heisgastemperatur Verdichter 1                                                       | B9: Hot gas temperature compressor 1                                            | °C   | -999.9 | 999.9 | R         |
| 20        | B10: Sauggastemperatur                                                                   | B10: Suction gas temperature                                                    | °C   | -999.9 | 999.9 | R         |
| 21        | B11: Hochdruck                                                                           | B11: High pressure                                                              | bar  | -1.0   | 99.9  | R         |
| 22        | B11: Kondensationstemperatur                                                             | B11: Condensation temperature                                                   | °C   | -999.9 | 999.9 | R         |
| 23        | B12: Niederdruck                                                                         | B12: Low pressure                                                               | bar  | -1.0   | 99.9  | R         |
| 24        | B12: Verdampfungstemperatur                                                              | B12: Evaporation temperature                                                    | °C   | -999.9 | 999.9 | R         |
| 25        | Ueberhitzung Sollwert                                                                    | Superheat setpoint                                                              | K    | -72.0  | 324.0 | R         |
| 26        | Ueberhitzung Istwert                                                                     | Superheat actual value                                                          | K    | -72.0  | 324.0 | R         |
| 27        | Öffnung EVD in %                                                                         | EVD opening in %                                                                | %    | 0      | 100   | R         |
| 28        | Y1: Lüfter / Solepumpe; Kondensatorpumpe; Mischer                                        | Y1: Fan / brine pump; condenser pump; mixer                                     | V    | 0      | 100.0 | R         |
| 29        | Y2: Lüfter / Solepumpe; Kondensatorpumpe; Mischer                                        | Y2: Fan / brine pump; condenser pump; mixer                                     | V    | 0      | 100.0 | R         |
| 30        | Y3: Lüfter / Solepumpe; Kondensatorpumpe; Mischer                                        | Y3: Fan / brine pump; condenser pump; mixer                                     | V    | 0      | 100.0 | R         |
| 31        | Y4: Lüfter / Solepumpe; Kondensatorpumpe; Mischer                                        | Y4: Fan / brine pump; condenser pump; mixer                                     | V    | 0      | 100.0 | R         |
| 32        | Anforderung 0-100%                                                                       | Demand 0-100%                                                                   | %    | 0      | 100.0 | R         |
| 33        | Leistung 0-100%                                                                          | Power 0-100%                                                                    | %    | 0      | 100.0 | R         |
| 34        | Rotorgeschwindigkeit skaliert 0% - 100%                                                  | Rotor speed scaled 0%-100%                                                      | %    | 0      | 99.9  | R         |
| 35        | Rotorgeschwindigkeit (Umdrehungen pro Sekunde)                                           | Rotor speed (revolutions per second)                                            | rps  | 0      | 999.9 | R         |
| 36        | Motor Strom                                                                              | Motor current                                                                   | A    | 0      | 99.9  | R         |
| 37        | Spreizung Quelle Istwert                                                                 | Source spread actual value                                                      | K    | 0      | 99.9  | R         |
| 38        | Spreizung Senke Istwert                                                                  | Sink spread actual value                                                        | K    | 0      | 99.9  | R         |
| 39        | B1: Anzeige in Fehlerhistorie                                                            | B1: Displayed in fault history                                                  | °C   | -999.9 | 999.9 | R         |
| 40        | B2: Anzeige in Fehlerhistorie                                                            | B2: Displayed in fault history                                                  | °C   | -999.9 | 999.9 | R         |
| 41        | B3: Anzeige in Fehlerhistorie                                                            | B3: Displayed in fault history                                                  | °C   | -999.9 | 999.9 | R         |
| 42        | B4: Anzeige in Fehlerhistorie                                                            | B4: Displayed in fault history                                                  | °C   | -999.9 | 999.9 | R         |
| 43        | B5: Anzeige in Fehlerhistorie                                                            | B5: Displayed in fault history                                                  | °C   | -999.9 | 999.9 | R         |
| 44        | B6: Anzeige in Fehlerhistorie                                                            | B6: Displayed in fault history                                                  | °C   | -999.9 | 999.9 | R         |
| 45        | B7: Anzeige in Fehlerhistorie                                                            | B7: Displayed in fault history                                                  | °C   | -999.9 | 999.9 | R         |
| 46        | B8: Anzeige in Fehlerhistorie                                                            | B8: Displayed in fault history                                                  | °C   | -999.9 | 999.9 | R         |
| 47        | B9: Anzeige in Fehlerhistorie                                                            | B9: Displayed in fault history                                                  | °C   | -999.9 | 999.9 | R         |
| 48        | B10: Anzeige in Fehlerhistorie                                                           | B10: Displayed in fault history                                                 | °C   | -999.9 | 999.9 | R         |
| 49        | B11: Anzeige in Fehlerhistorie                                                           | B11: Displayed in fault history                                                 | °C   | -999.9 | 999.9 | R         |
| 50        | B12: Anzeige in Fehlerhistorie                                                           | B12: Displayed in fault history                                                 | °C   | -999.9 | 999.9 | R         |
| 51        | aktueller Sollwert Historie                                                              | Current setpoint history                                                        | °C   | -20.0  | 90.0  | R         |
| 52        | Leistung 0-100% Historie                                                                 | Power 0-100% history                                                            | %    | 0      | 100.0 | R         |
| 53        | Gschw. Anforderung [ 0.0% - 100.0%] Historie                                             | Speed demand [0.0%-100.0%] history                                              | %    | 0      | 100.0 | R         |
| 54        | Rotorgeschwindigkeit skaliert 0% - 100% Historie                                         | Rotor speed scaled 0%-100% history                                              | %    | 0      | 100.0 | R         |
| 55        | Rotorgeschwindigkeit (Umdrehungen pro Sekunde) Historie                                  | Rotor speed (revolutions per second) history                                    | rps  | 0      | 130.0 | R         |
| 56        | Motorstrom Historie                                                                      | Motor current history                                                           | A    | 0      | 99.9  | R         |
| 57        | Drehzahlbegrenzung Inverter Heizen                                                       | Speed limitation inverter heating                                               | %    | 0.0    | 100.0 | R/W       |
| 58        | Drehzahlbegrenzung Inverter Kühlen                                                       | Speed limitation inverter cooling                                               | %    | 0.0    | 100.0 | R/W       |
| 59        | Drehzahlbegrenzung Inverter Warmwasser                                                   | Speed limitation inverter hot water                                             | %    | 0.0    | 100.0 | R/W       |
| 60        | Leistungsaufnahme                                                                        | Power consumption                                                               | W    | 0      | 999   | R         |
| 61        | Leistungsabgabe                                                                          | Power output                                                                    | W    | 0      | 999   | R         |
| 62        | COP                                                                                      | COP                                                                             | ---  | 0      | 99.9  | R         |
| 63        | Heizsollwert Mischer intern oder Mischerboard Mischer 1                                  | Heating setpoint mixer internal or mixer board mixer 1                          | °C   | 7.0    | 90.0  | R/W       |
| 64        | Heizsollwert Absenkung Mischer intern oder Mischerboard Mischer 1                        | Heating setpoint setback mixer internal or mixer board mixer 1                  | °C   | 7.0    | 90.0  | R/W       |
| 65        | errechneter Heizsollwert Mischer intern oder Mischerboard Mischer 1                      | Calculated heating setpoint mixer internal or mixer board mixer 1               | °C   | 7.0    | 90.0  | R         |
| 66        | Kühlsollwert Mischer intern oder Mischerboard Mischer 1                                  | Cooling setpoint mixer internal or mixer board mixer 1                          | °C   | 7.0    | 90.0  | R/W       |
| 67        | Kühlsollwert Absenkung Mischer intern oder Mischerboard Mischer 1                        | Cooling setpoint setback mixer internal or mixer board mixer 1                  | °C   | 7.0    | 90.0  | R/W       |
| 68        | errechneter Kühlsollwert Mischer intern oder Mischerboard Mischer 1                      | Calculated cooling setpoint mixer internal or mixer board mixer 1               | °C   | 7.0    | 90.0  | R         |
| 69        | Sollwert Mischerstellung für Mischer intern oder Mischerboard Mischer 1                  | Setpoint mixer position for mixer internal or mixer board mixer 1               | %    | 0.0    | 100.0 | R         |
| 70        | Istwert Mischerstellung Mischerboard Mischer 1                                           | Actual mixer position mixer board mixer 1                                       | %    | 0.0    | 100.0 | R         |
| 71        | Vorlauftemperatur Mischkreis 1                                                           | Flow temperature mixing circuit 1                                               | °C   | -20.0  | 105.0 | R         |
| 72        | Heizsollwert Mischerboard Mischer 2                                                      | Heating setpoint mixer board mixer 2                                            | °C   | 7.0    | 90.0  | R/W       |
| 73        | Heizsollwert Absenkung Mischerboard Mischer 2                                            | Heating setpoint setback mixer board mixer 2                                    | °C   | 7.0    | 90.0  | R/W       |
| 74        | errechneter Heizsollwert Mischerboard Mischer 2                                          | Calculated heating setpoint mixer board mixer 2                                 | °C   | 7.0    | 90.0  | R         |
| 75        | Kühlsollwert Mischerboard Mischer 2                                                      | Cooling setpoint mixer board mixer 2                                            | °C   | 7.0    | 90.0  | R/W       |
| 76        | Kühlsollwert Absenkung Mischerboard Mischer 2                                            | Cooling setpoint setback mixer board mixer 2                                    | °C   | 7.0    | 90.0  | R/W       |
| 77        | errechneter Kühlsollwert Mischerboard Mischer 2                                          | Calculated cooling setpoint mixer board mixer 2                                 | °C   | 7.0    | 90.0  | R         |
| 78        | Sollwert Mischerstellung Mischerboard Mischer 2                                          | Setpoint mixer position mixer board mixer 2                                     | %    | 0.0    | 100.0 | R         |
| 79        | Istwert Mischerstellung Mischerboard Mischer 2                                           | Actual mixer position mixer board mixer 2                                       | %    | 0.0    | 100.0 | R         |
| 80        | Vorlauftemperatur Mischkreis 2                                                           | Flow temperature mixing circuit 2                                               | °C   | -20.0  | 105.0 | R         |
| 81        | Heizsollwert Mischerboard Mischer 3                                                      | Heating setpoint mixer board mixer 3                                            | °C   | 7.0    | 90.0  | R/W       |
| 82        | Heizsollwert Absenkung Mischerboard Mischer 3                                            | Heating setpoint setback mixer board mixer 3                                    | °C   | 7.0    | 90.0  | R/W       |
| 83        | errechneter Heizsollwert Mischerboard Mischer 3                                          | Calculated heating setpoint mixer board mixer 3                                 | °C   | 7.0    | 90.0  | R         |
| 84        | Kühlsollwert Mischerboard Mischer 3                                                      | Cooling setpoint mixer board mixer 3                                            | °C   | 7.0    | 90.0  | R/W       |
| 85        | Kühlsollwert Absenkung Mischerboard Mischer 3                                            | Cooling setpoint setback mixer board mixer 3                                    | °C   | 7.0    | 90.0  | R/W       |
| 86        | errechneter Kühlsollwert Mischerboard Mischer 3                                          | Calculated cooling setpoint mixer board mixer 3                                 | °C   | 7.0    | 90.0  | R         |
| 87        | Sollwert Mischerstellung Mischerboard Mischer 3                                          | Setpoint mixer position mixer board mixer 3                                     | %    | 0.0    | 100.0 | R         |
| 88        | Istwert Mischerstellung Mischerboard Mischer 3                                           | Actual mixer position mixer board mixer 3                                       | %    | 0.0    | 100.0 | R         |
| 89        | Vorlauftemperatur Mischkreis 3                                                           | Flow temperature mixing circuit 3                                               | °C   | -20.0  | 105.0 | R         |
| 90        | Heizsollwert Mischerboard Mischer 4                                                      | Heating setpoint mixer board mixer 4                                            | °C   | 7.0    | 90.0  | R/W       |
| 91        | Heizsollwert Absenkung Mischerboard Mischer 4                                            | Heating setpoint setback mixer board mixer 4                                    | °C   | 7.0    | 90.0  | R/W       |
| 92        | errechneter Heizsollwert Mischerboard Mischer 4                                          | Calculated heating setpoint mixer board mixer 4                                 | °C   | 7.0    | 90.0  | R         |
| 93        | Kühlsollwert Mischerboard Mischer 4                                                      | Cooling setpoint mixer board mixer 4                                            | °C   | 7.0    | 90.0  | R/W       |
| 94        | Kühlsollwert Absenkung Mischerboard Mischer 4                                            | Cooling setpoint setback mixer board mixer 4                                    | °C   | 7.0    | 90.0  | R/W       |
| 95        | errechneter Kühlsollwert Mischerboard Mischer 4                                          | Calculated cooling setpoint mixer board mixer 4                                 | °C   | 7.0    | 90.0  | R         |
| 96        | Sollwert Mischerstellung Mischerboard Mischer 4                                          | Setpoint mixer position mixer board mixer 4                                     | %    | 0.0    | 100.0 | R         |
| 97        | Istwert Mischerstellung Mischerboard Mischer 4                                           | Actual mixer position mixer board mixer 4                                       | %    | 0.0    | 100.0 | R         |
| 98        | Vorlauftemperatur Mischkreis 4                                                           | Flow temperature mixing circuit 4                                               | °C   | -20.0  | 105.0 | R         |

### Integer addresses

| ModbusRTU | Description_DE                        | Description_EN                             | Unit    | Min  | Max   | Direction | States                                                               |
|-----------|---------------------------------------|--------------------------------------------|---------|------|-------|-----------|----------------------------------------------------------------------|
| 209       | Betriebsmodus über Webcontroll        | Operating mode via web control             | ---     | 0    | 3     | R/W       | 0; 1; 2; 3                                                           |
| 210       | Handbetrieb Heizen Kühlen             | Manual mode heating/cooling                | ---     | 0    | 3     | R/W       | 0; 1; 2; 3                                                           |
| 211       | Aktueller Betriebsstatus              | Current operating status                   | ---     | 0    | 21    | R         | 0; 1; 2; 3; 4; 5; 6; 7; 8; 9; 10; 11; 12; 13; 14; 15; 16; 18; 19; 21 |
| 212       | Uhrzeit : Stunde                      | Time: hour                                 | h       | 0    | 23    | R         | ---                                                                  |
| 213       | Uhrzeit : Minute                      | Time: minute                               | ---     | 0    | 59    | R         | ---                                                                  |
| 214       | Uhrzeit : Tag                         | Time: day                                  | ---     | 1    | 31    | R         | ---                                                                  |
| 215       | Uhrzeit : Monat                       | Time: month                                | ---     | 1    | 12    | R         | ---                                                                  |
| 216       | Uhrzeit : Jahr                        | Time: year                                 | ---     | 0    | 99    | R         | ---                                                                  |
| 217       | Betriebsstunden x10 Erzeuger 1        | Operating hours x10 generator 1            | h       | 0    | 32767 | R         | ---                                                                  |
| 218       | Betriebsstunden x1 Erzeuger 1         | Operating hours x1 generator 1             | h       | 0    | 9     | R         | ---                                                                  |
| 219       | Schaltungen x10 Erzeuger 1            | Switching cycles x10 generator 1           | Starts  | 0    | 32767 | R         | ---                                                                  |
| 220       | Schaltungen x1 Erzeuger 1             | Switching cycles x1 generator 1            | Starts  | 0    | 9     | R         | ---                                                                  |
| 221       | Betriebsstunden x10 Erzeuger 2        | Operating hours x10 generator 2            | h       | 0    | 32767 | R         | ---                                                                  |
| 222       | Betriebsstunden x1 Erzeuger 2         | Operating hours x1 generator 2             | h       | 0    | 9     | R         | ---                                                                  |
| 223       | Schaltungen x10 Erzeuger 2            | Switching cycles x10 generator 2           | Starts  | 0    | 32767 | R         | ---                                                                  |
| 224       | Schaltungen x1 Erzeuger 2             | Switching cycles x1 generator 2            | Starts  | 0    | 9     | R         | ---                                                                  |
| 225       | Betriebsstunden x10 Erzeuger 3        | Operating hours x10 generator 3            | h       | 0    | 32767 | R         | ---                                                                  |
| 226       | Betriebsstunden x1 Erzeuger 3         | Operating hours x1 generator 3             | h       | 0    | 9     | R         | ---                                                                  |
| 227       | Schaltungen x10 Erzeuger 3            | Switching cycles x10 generator 3           | Starts  | 0    | 32767 | R         | ---                                                                  |
| 228       | Schaltungen x1 Erzeuger 3             | Switching cycles x1 generator 3            | Starts  | 0    | 9     | R         | ---                                                                  |
| 229       | Betriebsstunden x10 Erzeuger 4        | Operating hours x10 generator 4            | h       | 0    | 32767 | R         | ---                                                                  |
| 230       | Betriebsstunden x1 Erzeuger 4         | Operating hours x1 generator 4             | h       | 0    | 9     | R         | ---                                                                  |
| 231       | Schaltungen x10 Erzeuger 4            | Switching cycles x10 generator 4           | Starts  | 0    | 32767 | R         | ---                                                                  |
| 232       | Schaltungen x1 Erzeuger 4             | Switching cycles x1 generator 4            | Starts  | 0    | 9     | R         | ---                                                                  |
| 233       | Betriebsstunden x10 Erzeuger Inverter | Operating hours x10 generator inverter     | h       | 0    | 32767 | R         | ---                                                                  |
| 234       | Betriebsstunden x1 Erzeuger Inverter  | Operating hours x1 generator inverter      | h       | 0    | 9     | R         | ---                                                                  |
| 235       | Schaltungen x10 Erzeuger Inverter     | Switching cycles x10 generator inverter    | Starts  | 0    | 32767 | R         | ---                                                                  |
| 236       | Schaltungen x1 Erzeuger Inverter      | Switching cycles x1 generator inverter     | Starts  | 0    | 9     | R         | ---                                                                  |
| 237       | Betriebsstunden x10 Zusatzerzeuger    | Operating hours x10 auxiliary generator    | h       | 0    | 32767 | R         | ---                                                                  |
| 238       | Betriebsstunden x1 Zusatzerzeuger     | Operating hours x1 auxiliary generator     | h       | 0    | 9     | R         | ---                                                                  |
| 239       | Schaltungen x10 Zusatzerzeuger        | Switching cycles x10 auxiliary generator   | Starts  | 0    | 32767 | R         | ---                                                                  |
| 240       | Schaltungen x1 Zusatzerzeuger         | Switching cycles x1 auxiliary generator    | Starts  | 0    | 9     | R         | ---                                                                  |
| 241       | Erzeugerfolge                         | Generator sequence                         | ---     | 1    | 5     | R         | ---                                                                  |
| 242       | Erzeuger1: Status                     | Generator 1: status                        | ---     | 0    | 6     | R         | 0; 1; 2; 3; 4; 5; 6                                                  |
| 243       | V1 Countdown Sperrzeit                | V1 countdown lockout time                  | Minuten | 0    | 999   | R         | ---                                                                  |
| 244       | V1_Countdown_Laufzeit_min             | V1 countdown minimum runtime               | Minuten | 0    | 999   | R         | ---                                                                  |
| 245       | V1_Countdown_Wartezeit                | V1 countdown wait time                     | Minuten | 0    | 999   | R         | ---                                                                  |
| 246       | Erzeuger2_Status                      | Generator 2: status                        | ---     | 0    | 6     | R         | 0; 1; 2; 3; 4; 5; 6                                                  |
| 247       | V2_Countdown_Sperrzeit                | V2 countdown lockout time                  | Minuten | 0    | 999   | R         | ---                                                                  |
| 248       | V2_Countdown_Laufzeit_min             | V2 countdown minimum runtime               | Minuten | 0    | 999   | R         | ---                                                                  |
| 249       | V2_Countdown_Wartezeit                | V2 countdown wait time                     | Minuten | 0    | 999   | R         | ---                                                                  |
| 250       | Erzeuger3_Status                      | Generator 3: status                        | ---     | 0    | 6     | R         | 0; 1; 2; 3; 4; 5; 6                                                  |
| 251       | V3_Countdown_Sperrzeit                | V3 countdown lockout time                  | Minuten | 0    | 999   | R         | ---                                                                  |
| 252       | V3_Countdown_Laufzeit_min             | V3 countdown minimum runtime               | Minuten | 0    | 999   | R         | ---                                                                  |
| 253       | V3_Countdown_Wartezeit                | V3 countdown wait time                     | Minuten | 0    | 999   | R         | ---                                                                  |
| 254       | Erzeuger4: Status                     | Generator 4: status                        | ---     | 0    | 6     | R         | 0; 1; 2; 3; 4; 5; 6                                                  |
| 255       | V4_Countdown_Sperrzeit                | V4 countdown lockout time                  | Minuten | 0    | 999   | R         | ---                                                                  |
| 256       | V4_Countdown_Laufzeit_min             | V4 countdown minimum runtime               | Minuten | 0    | 999   | R         | ---                                                                  |
| 257       | V4_Countdown_Wartezeit                | V4 countdown wait time                     | Minuten | 0    | 999   | R         | ---                                                                  |
| 258       | Erzeuger Inverter: Status             | Generator inverter: status                 | ---     | 0    | 10    | R         | 0; 1; 2; 3; 4; 5; 6                                                  |
| 259       | ErzeugerZ_Status                      | Auxiliary generator: status                | ---     | 0    | 10    | R         | 0; 1; 2; 3; 4; 5; 6                                                  |
| 260       | ZH_Countdown_Sperrzeit                | Auxiliary heater countdown lockout time    | Minuten | 0    | 999   | R         | ---                                                                  |
| 261       | ZH_Countdown_Laufzeit_min             | Auxiliary heater countdown minimum runtime | Minuten | 0    | 999   | R         | ---                                                                  |
| 262       | Anzahl_Abtauvorgaenge                 | Number of defrost cycles                   | ---     | 0    | 32767 | R/W       | ---                                                                  |
| 263       | letzte Meldung in der Historie        | Last message in history                    | ---     | 0    | 32767 | R         | ---                                                                  |
| 264       | Anzahl Meldung in der Historie        | Number of messages in history              | ---     | 0    | 32767 | R         | ---                                                                  |
| 265       | Speichernummer in der Historie        | Memory number in history                   | ---     | 0    | 999   | R/W       | ---                                                                  |
| 266       | Stunde des Fehlers in der Historie    | Hour of fault in history                   | ---     | 0    | 99    | R         | ---                                                                  |
| 267       | Minute des Fehlers in der Historie    | Minute of fault in history                 | ---     | 0    | 99    | R         | ---                                                                  |
| 268       | Tag des Fehlers in der Historie       | Day of fault in history                    | ---     | 0    | 99    | R         | ---                                                                  |
| 269       | Monat des Fehlers in der Historie     | Month of fault in history                  | ---     | 0    | 99    | R         | ---                                                                  |
| 270       | Jahr des Fehlers in der Historie      | Year of fault in history                   | ---     | 0    | 99    | R         | ---                                                                  |
| 271       | Fehlerart in der Historie             | Fault type in history                      | ---     | 0    | 999   | R         | ---                                                                  |
| 272       | Aktueller Betriebsstatus Historie     | Current operating status history           | ---     | 0    | 21    | R         | 0; 1; 2; 3; 4; 5; 6; 7; 8; 9; 10; 11; 12; 13; 14; 15; 16; 18; 19; 21 |
| 273       | Erzeuger1: Status Historie            | Generator 1: status history                | ---     | 0    | 6     | R         | 0; 1; 2; 3; 4; 5; 6                                                  |
| 274       | Erzeuger2: Status Historie            | Generator 2: status history                | ---     | 0    | 6     | R         | 0; 1; 2; 3; 4; 5; 6                                                  |
| 275       | Erzeuger3: Status Historie            | Generator 3: status history                | ---     | 0    | 6     | R         | 0; 1; 2; 3; 4; 5; 6                                                  |
| 276       | Erzeuger4: Status Historie            | Generator 4: status history                | ---     | 0    | 6     | R         | 0; 1; 2; 3; 4; 5; 6                                                  |
| 277       | Erzeuger Inverter: Status Historie    | Generator inverter: status history         | ---     | 0    | 6     | R         | ---                                                                  |
| 278       | Inverter Temperatur Historie          | Inverter temperature history               | °C      | -200 | 2000  | R         | ---                                                                  |
| 279       | Motorspannung Historie                | Motor voltage history                      | V       | 0    | 999   | R         | ---                                                                  |
| 280       | Verdichterlaufzeit Historie           | Compressor runtime history                 | s       | 0    | 32000 | R         | ---                                                                  |
| 281       | Inverterzustand in der Historie       | Inverter state in history                  | ---     | 0    | 19    | R         | 0; 1; 2; 3; 4; 5; 6; 7; 8; 9; 10; 11; 12; 13; 14; 15; 16; 17; 18; 19 |
| 282       | Zusatzheizung: Status Historie        | Auxiliary heater: status history           | ---     | 0    | 10    | R         | 0; 1; 2; 3; 4; 5; 6                                                  |
| 283       | Status Abtauung                       | Defrost status                             | ---     | 0    | 8     | R         | 0; 1; 2; 3; 4; 5; 6; 7; 8                                            |
| 284       | Countown Sperrzeit                    | Countdown lockout time                     | Minuten | 0    | 999   | R         | ---                                                                  |
| 285       | ersetze Erzeuger bei Aktivierung      | Replace generator on activation            | ---     | 0    | 1     | R/W       | ---                                                                  |
| 286       | Mischer1 Aktivierung Bereich B        | Mixer 1 activation area B                  | ---     | 0    | 1     | R/W       | 0; 1                                                                 |
| 287       | Mischer2 Aktivierung Bereich B        | Mixer 2 activation area B                  | ---     | 0    | 1     | R/W       | 0; 1                                                                 |
| 288       | Mischer3 Aktivierung Bereich B        | Mixer 3 activation area B                  | ---     | 0    | 1     | R/W       | 0; 1                                                                 |
| 289       | Mischer4 Aktivierung Bereich B        | Mixer 4 activation area B                  | ---     | 0    | 1     | R/W       | 0; 1                                                                 |

## YAML configuration templates

The `name` property is optional, it can be set to override the default names.

### Binary Sensors, read-only

```yaml
binary_sensor:
  - id: smartheat_digital_1
    platform: smartheat
    address: 1
    trigger_on_initial_state: true
    state_topic: ${mqtt_smartheat_topic}/digital_1

  - id: smartheat_digital_2
    platform: smartheat
    address: 2
    trigger_on_initial_state: true
    state_topic: ${mqtt_smartheat_topic}/digital_2

  - id: smartheat_digital_3
    platform: smartheat
    address: 3
    trigger_on_initial_state: true
    state_topic: ${mqtt_smartheat_topic}/digital_3

  - id: smartheat_digital_4
    platform: smartheat
    address: 4
    trigger_on_initial_state: true
    state_topic: ${mqtt_smartheat_topic}/digital_4

  - id: smartheat_digital_5
    platform: smartheat
    address: 5
    trigger_on_initial_state: true
    state_topic: ${mqtt_smartheat_topic}/digital_5

  - id: smartheat_digital_6
    platform: smartheat
    address: 6
    trigger_on_initial_state: true
    state_topic: ${mqtt_smartheat_topic}/digital_6

  - id: smartheat_digital_7
    platform: smartheat
    address: 7
    trigger_on_initial_state: true
    state_topic: ${mqtt_smartheat_topic}/digital_7

  - id: smartheat_digital_8
    platform: smartheat
    address: 8
    trigger_on_initial_state: true
    state_topic: ${mqtt_smartheat_topic}/digital_8

  - id: smartheat_digital_9
    platform: smartheat
    address: 9
    trigger_on_initial_state: true
    state_topic: ${mqtt_smartheat_topic}/digital_9

  - id: smartheat_digital_10
    platform: smartheat
    address: 10
    trigger_on_initial_state: true
    state_topic: ${mqtt_smartheat_topic}/digital_10

  - id: smartheat_digital_11
    platform: smartheat
    address: 11
    trigger_on_initial_state: true
    state_topic: ${mqtt_smartheat_topic}/digital_11

  - id: smartheat_digital_12
    platform: smartheat
    address: 12
    trigger_on_initial_state: true
    state_topic: ${mqtt_smartheat_topic}/digital_12

  - id: smartheat_digital_13
    platform: smartheat
    address: 13
    trigger_on_initial_state: true
    state_topic: ${mqtt_smartheat_topic}/digital_13

  - id: smartheat_digital_14
    platform: smartheat
    address: 14
    trigger_on_initial_state: true
    state_topic: ${mqtt_smartheat_topic}/digital_14

  - id: smartheat_digital_15
    platform: smartheat
    address: 15
    trigger_on_initial_state: true
    state_topic: ${mqtt_smartheat_topic}/digital_15

  - id: smartheat_digital_16
    platform: smartheat
    address: 16
    trigger_on_initial_state: true
    state_topic: ${mqtt_smartheat_topic}/digital_16

  - id: smartheat_digital_17
    platform: smartheat
    address: 17
    trigger_on_initial_state: true
    state_topic: ${mqtt_smartheat_topic}/digital_17

  - id: smartheat_digital_18
    platform: smartheat
    address: 18
    trigger_on_initial_state: true
    state_topic: ${mqtt_smartheat_topic}/digital_18

  - id: smartheat_digital_19
    platform: smartheat
    address: 19
    trigger_on_initial_state: true
    state_topic: ${mqtt_smartheat_topic}/digital_19

  - id: smartheat_digital_20
    platform: smartheat
    address: 20
    trigger_on_initial_state: true
    state_topic: ${mqtt_smartheat_topic}/digital_20

  - id: smartheat_digital_21
    platform: smartheat
    address: 21
    trigger_on_initial_state: true
    state_topic: ${mqtt_smartheat_topic}/digital_21

  - id: smartheat_digital_22
    platform: smartheat
    address: 22
    trigger_on_initial_state: true
    state_topic: ${mqtt_smartheat_topic}/digital_22

  - id: smartheat_digital_23
    platform: smartheat
    address: 23
    trigger_on_initial_state: true
    state_topic: ${mqtt_smartheat_topic}/digital_23

  - id: smartheat_digital_24
    platform: smartheat
    address: 24
    trigger_on_initial_state: true
    state_topic: ${mqtt_smartheat_topic}/digital_24

  - id: smartheat_digital_25
    platform: smartheat
    address: 25
    trigger_on_initial_state: true
    state_topic: ${mqtt_smartheat_topic}/digital_25

# 26-27 -> R/W -> switch

  - id: smartheat_digital_28
    platform: smartheat
    address: 28
    trigger_on_initial_state: true
    state_topic: ${mqtt_smartheat_topic}/digital_28

# 29-30 -> R/W -> switch

  - id: smartheat_digital_31
    platform: smartheat
    address: 31
    trigger_on_initial_state: true
    state_topic: ${mqtt_smartheat_topic}/digital_31

  - id: smartheat_digital_32
    platform: smartheat
    address: 32
    trigger_on_initial_state: true
    state_topic: ${mqtt_smartheat_topic}/digital_32

  - id: smartheat_digital_33
    platform: smartheat
    address: 33
    trigger_on_initial_state: true
    state_topic: ${mqtt_smartheat_topic}/digital_33

  - id: smartheat_digital_34
    platform: smartheat
    address: 34
    trigger_on_initial_state: true
    state_topic: ${mqtt_smartheat_topic}/digital_34
```

### Sensors, read-only

```yaml
  - id: smartheat_analog_7
    platform: smartheat
    address: 7
    state_topic: ${mqtt_smartheat_topic}/analog_7

  - id: smartheat_analog_8
    platform: smartheat
    address: 8
    state_topic: ${mqtt_smartheat_topic}/analog_8

  - id: smartheat_analog_9
    platform: smartheat
    address: 9
    state_topic: ${mqtt_smartheat_topic}/analog_9

  - id: smartheat_analog_10
    platform: smartheat
    address: 10
    state_topic: ${mqtt_smartheat_topic}/analog_10

  - id: smartheat_analog_11
    platform: smartheat
    address: 11
    state_topic: ${mqtt_smartheat_topic}/analog_11

  - id: smartheat_analog_12
    platform: smartheat
    address: 12
    state_topic: ${mqtt_smartheat_topic}/analog_12

  - id: smartheat_analog_13
    platform: smartheat
    address: 13
    state_topic: ${mqtt_smartheat_topic}/analog_13

  - id: smartheat_analog_14
    platform: smartheat
    address: 14
    state_topic: ${mqtt_smartheat_topic}/analog_14

  - id: smartheat_analog_15
    platform: smartheat
    address: 15
    state_topic: ${mqtt_smartheat_topic}/analog_15

  - id: smartheat_analog_16
    platform: smartheat
    address: 16
    state_topic: ${mqtt_smartheat_topic}/analog_16

  - id: smartheat_analog_17
    platform: smartheat
    address: 17
    state_topic: ${mqtt_smartheat_topic}/analog_17

  - id: smartheat_analog_18
    platform: smartheat
    address: 18
    state_topic: ${mqtt_smartheat_topic}/analog_18

  - id: smartheat_analog_19
    platform: smartheat
    address: 19
    state_topic: ${mqtt_smartheat_topic}/analog_19

  - id: smartheat_analog_20
    platform: smartheat
    address: 20
    state_topic: ${mqtt_smartheat_topic}/analog_20

  - id: smartheat_analog_21
    platform: smartheat
    address: 21
    filters:
      - multiply: 10
    state_topic: ${mqtt_smartheat_topic}/analog_21

  - id: smartheat_analog_22
    platform: smartheat
    address: 22
    state_topic: ${mqtt_smartheat_topic}/analog_22

  - id: smartheat_analog_23
    platform: smartheat
    address: 23
    filters:
      - multiply: 10
    state_topic: ${mqtt_smartheat_topic}/analog_23

  - id: smartheat_analog_24
    platform: smartheat
    address: 24
    state_topic: ${mqtt_smartheat_topic}/analog_24

  - id: smartheat_analog_25
    platform: smartheat
    address: 25
    state_topic: ${mqtt_smartheat_topic}/analog_25

  - id: smartheat_analog_26
    platform: smartheat
    address: 26
    state_topic: ${mqtt_smartheat_topic}/analog_26

  - id: smartheat_analog_27
    platform: smartheat
    address: 27
    state_topic: ${mqtt_smartheat_topic}/analog_27

  - id: smartheat_analog_28
    platform: smartheat
    address: 28
    state_topic: ${mqtt_smartheat_topic}/analog_28

  - id: smartheat_analog_29
    platform: smartheat
    address: 29
    state_topic: ${mqtt_smartheat_topic}/analog_29

  - id: smartheat_analog_30
    platform: smartheat
    address: 30
    state_topic: ${mqtt_smartheat_topic}/analog_30

  - id: smartheat_analog_31
    platform: smartheat
    address: 31
    state_topic: ${mqtt_smartheat_topic}/analog_31

  - id: smartheat_analog_32
    platform: smartheat
    address: 32
    state_topic: ${mqtt_smartheat_topic}/analog_32

  - id: smartheat_analog_33
    platform: smartheat
    address: 33
    state_topic: ${mqtt_smartheat_topic}/analog_33

  - id: smartheat_analog_34
    platform: smartheat
    address: 34
    state_topic: ${mqtt_smartheat_topic}/analog_34

  - id: smartheat_analog_35
    platform: smartheat
    address: 35
    state_topic: ${mqtt_smartheat_topic}/analog_35

  - id: smartheat_analog_36
    platform: smartheat
    address: 36
    state_topic: ${mqtt_smartheat_topic}/analog_36

  - id: smartheat_analog_37
    platform: smartheat
    address: 37
    state_topic: ${mqtt_smartheat_topic}/analog_37

  - id: smartheat_analog_38
    platform: smartheat
    address: 38
    state_topic: ${mqtt_smartheat_topic}/analog_38

  - id: smartheat_analog_39
    platform: smartheat
    address: 39
    state_topic: ${mqtt_smartheat_topic}/analog_39

  - id: smartheat_analog_40
    platform: smartheat
    address: 40
    state_topic: ${mqtt_smartheat_topic}/analog_40

  - id: smartheat_analog_41
    platform: smartheat
    address: 41
    state_topic: ${mqtt_smartheat_topic}/analog_41

  - id: smartheat_analog_42
    platform: smartheat
    address: 42
    state_topic: ${mqtt_smartheat_topic}/analog_42

  - id: smartheat_analog_43
    platform: smartheat
    address: 43
    state_topic: ${mqtt_smartheat_topic}/analog_43

  - id: smartheat_analog_44
    platform: smartheat
    address: 44
    state_topic: ${mqtt_smartheat_topic}/analog_44

  - id: smartheat_analog_45
    platform: smartheat
    address: 45
    state_topic: ${mqtt_smartheat_topic}/analog_45

  - id: smartheat_analog_46
    platform: smartheat
    address: 46
    state_topic: ${mqtt_smartheat_topic}/analog_46

  - id: smartheat_analog_47
    platform: smartheat
    address: 47
    state_topic: ${mqtt_smartheat_topic}/analog_47

  - id: smartheat_analog_48
    platform: smartheat
    address: 48
    state_topic: ${mqtt_smartheat_topic}/analog_48

  - id: smartheat_analog_49
    platform: smartheat
    address: 49
    state_topic: ${mqtt_smartheat_topic}/analog_49

  - id: smartheat_analog_50
    platform: smartheat
    address: 50
    state_topic: ${mqtt_smartheat_topic}/analog_50

  - id: smartheat_analog_51
    platform: smartheat
    address: 51
    state_topic: ${mqtt_smartheat_topic}/analog_51

  - id: smartheat_analog_52
    platform: smartheat
    address: 52
    state_topic: ${mqtt_smartheat_topic}/analog_52

  - id: smartheat_analog_53
    platform: smartheat
    address: 53
    state_topic: ${mqtt_smartheat_topic}/analog_53

  - id: smartheat_analog_54
    platform: smartheat
    address: 54
    state_topic: ${mqtt_smartheat_topic}/analog_54

  - id: smartheat_analog_55
    platform: smartheat
    address: 55
    state_topic: ${mqtt_smartheat_topic}/analog_55

  - id: smartheat_analog_56
    platform: smartheat
    address: 56
    state_topic: ${mqtt_smartheat_topic}/analog_56

# 57-50 -> R/W -> number

  - id: smartheat_analog_60
    platform: smartheat
    address: 60
    filters:
      - multiply: 100
    state_topic: ${mqtt_smartheat_topic}/analog_60

  - id: smartheat_analog_61
    platform: smartheat
    address: 61
    filters:
      - multiply: 100
    state_topic: ${mqtt_smartheat_topic}/analog_61

  - id: smartheat_analog_62
    platform: smartheat
    address: 62
    filters:
      - multiply: 10
    state_topic: ${mqtt_smartheat_topic}/analog_62

# 63-64 -> R/W -> number

  - id: smartheat_analog_65
    platform: smartheat
    address: 65
    state_topic: ${mqtt_smartheat_topic}/analog_65

# 66-67 -> R/W -> number

  - id: smartheat_analog_68
    platform: smartheat
    address: 68
    state_topic: ${mqtt_smartheat_topic}/analog_68

  - id: smartheat_analog_69
    platform: smartheat
    address: 69
    state_topic: ${mqtt_smartheat_topic}/analog_69

  - id: smartheat_analog_70
    platform: smartheat
    address: 70
    state_topic: ${mqtt_smartheat_topic}/analog_70

  - id: smartheat_analog_71
    platform: smartheat
    address: 71
    state_topic: ${mqtt_smartheat_topic}/analog_71

# 72-73 -> R/W -> number

  - id: smartheat_analog_74
    platform: smartheat
    address: 74
    state_topic: ${mqtt_smartheat_topic}/analog_74

# 75-76 -> R/W -> number

  - id: smartheat_analog_77
    platform: smartheat
    address: 77
    state_topic: ${mqtt_smartheat_topic}/analog_77

  - id: smartheat_analog_78
    platform: smartheat
    address: 78
    state_topic: ${mqtt_smartheat_topic}/analog_78

  - id: smartheat_analog_79
    platform: smartheat
    address: 79
    state_topic: ${mqtt_smartheat_topic}/analog_79

  - id: smartheat_analog_80
    platform: smartheat
    address: 80
    state_topic: ${mqtt_smartheat_topic}/analog_80

# 81-82 -> R/W -> number

  - id: smartheat_analog_83
    platform: smartheat
    address: 83
    state_topic: ${mqtt_smartheat_topic}/analog_83

# 84-85 -> R/W -> number

  - id: smartheat_analog_86
    platform: smartheat
    address: 86
    state_topic: ${mqtt_smartheat_topic}/analog_86

  - id: smartheat_analog_87
    platform: smartheat
    address: 87
    state_topic: ${mqtt_smartheat_topic}/analog_87

  - id: smartheat_analog_88
    platform: smartheat
    address: 88
    state_topic: ${mqtt_smartheat_topic}/analog_88

  - id: smartheat_analog_89
    platform: smartheat
    address: 89
    state_topic: ${mqtt_smartheat_topic}/analog_89

# 90-91 -> R/W -> number

  - id: smartheat_analog_92
    platform: smartheat
    address: 92
    state_topic: ${mqtt_smartheat_topic}/analog_92

# 93-94 -> R/W -> number

  - id: smartheat_analog_95
    platform: smartheat
    address: 95
    state_topic: ${mqtt_smartheat_topic}/analog_95

  - id: smartheat_analog_96
    platform: smartheat
    address: 96
    state_topic: ${mqtt_smartheat_topic}/analog_96

  - id: smartheat_analog_97
    platform: smartheat
    address: 97
    state_topic: ${mqtt_smartheat_topic}/analog_97

  - id: smartheat_analog_98
    platform: smartheat
    address: 98
    state_topic: ${mqtt_smartheat_topic}/analog_98

# 209-210 -> R/W -> number

  - id: smartheat_analog_211
    platform: smartheat
    address: 211
    state_topic: ${mqtt_smartheat_topic}/analog_211

  - id: smartheat_analog_212
    platform: smartheat
    address: 212
    state_topic: ${mqtt_smartheat_topic}/analog_212

  - id: smartheat_analog_213
    platform: smartheat
    address: 213
    state_topic: ${mqtt_smartheat_topic}/analog_213

  - id: smartheat_analog_214
    platform: smartheat
    address: 214
    state_topic: ${mqtt_smartheat_topic}/analog_214

  - id: smartheat_analog_215
    platform: smartheat
    address: 215
    state_topic: ${mqtt_smartheat_topic}/analog_215

  - id: smartheat_analog_216
    platform: smartheat
    address: 216
    state_topic: ${mqtt_smartheat_topic}/analog_216

  - id: smartheat_analog_217
    platform: smartheat
    address: 217
    state_topic: ${mqtt_smartheat_topic}/analog_217

  - id: smartheat_analog_218
    platform: smartheat
    address: 218
    state_topic: ${mqtt_smartheat_topic}/analog_218

  - id: smartheat_analog_219
    platform: smartheat
    address: 219
    state_topic: ${mqtt_smartheat_topic}/analog_219

  - id: smartheat_analog_220
    platform: smartheat
    address: 220
    state_topic: ${mqtt_smartheat_topic}/analog_220

  - id: smartheat_analog_221
    platform: smartheat
    address: 221
    state_topic: ${mqtt_smartheat_topic}/analog_221

  - id: smartheat_analog_222
    platform: smartheat
    address: 222
    state_topic: ${mqtt_smartheat_topic}/analog_222

  - id: smartheat_analog_223
    platform: smartheat
    address: 223
    state_topic: ${mqtt_smartheat_topic}/analog_223

  - id: smartheat_analog_224
    platform: smartheat
    address: 224
    state_topic: ${mqtt_smartheat_topic}/analog_224

  - id: smartheat_analog_225
    platform: smartheat
    address: 225
    state_topic: ${mqtt_smartheat_topic}/analog_225

  - id: smartheat_analog_226
    platform: smartheat
    address: 226
    state_topic: ${mqtt_smartheat_topic}/analog_226

  - id: smartheat_analog_227
    platform: smartheat
    address: 227
    state_topic: ${mqtt_smartheat_topic}/analog_227

  - id: smartheat_analog_228
    platform: smartheat
    address: 228
    state_topic: ${mqtt_smartheat_topic}/analog_228

  - id: smartheat_analog_229
    platform: smartheat
    address: 229
    state_topic: ${mqtt_smartheat_topic}/analog_229

  - id: smartheat_analog_230
    platform: smartheat
    address: 230
    state_topic: ${mqtt_smartheat_topic}/analog_230

  - id: smartheat_analog_231
    platform: smartheat
    address: 231
    state_topic: ${mqtt_smartheat_topic}/analog_231

  - id: smartheat_analog_232
    platform: smartheat
    address: 232
    state_topic: ${mqtt_smartheat_topic}/analog_232

  - id: smartheat_analog_233
    platform: smartheat
    address: 233
    state_topic: ${mqtt_smartheat_topic}/analog_233

  - id: smartheat_analog_234
    platform: smartheat
    address: 234
    state_topic: ${mqtt_smartheat_topic}/analog_234

  - id: smartheat_analog_235
    platform: smartheat
    address: 235
    state_topic: ${mqtt_smartheat_topic}/analog_235

  - id: smartheat_analog_236
    platform: smartheat
    address: 236
    state_topic: ${mqtt_smartheat_topic}/analog_236

  - id: smartheat_analog_237
    platform: smartheat
    address: 237
    state_topic: ${mqtt_smartheat_topic}/analog_237

  - id: smartheat_analog_238
    platform: smartheat
    address: 238
    state_topic: ${mqtt_smartheat_topic}/analog_238

  - id: smartheat_analog_239
    platform: smartheat
    address: 239
    state_topic: ${mqtt_smartheat_topic}/analog_239

  - id: smartheat_analog_240
    platform: smartheat
    address: 240
    state_topic: ${mqtt_smartheat_topic}/analog_240

  - id: smartheat_analog_241
    platform: smartheat
    address: 241
    state_topic: ${mqtt_smartheat_topic}/analog_241

  - id: smartheat_analog_242
    platform: smartheat
    address: 242
    state_topic: ${mqtt_smartheat_topic}/analog_242

  - id: smartheat_analog_243
    platform: smartheat
    address: 243
    state_topic: ${mqtt_smartheat_topic}/analog_243

  - id: smartheat_analog_244
    platform: smartheat
    address: 244
    state_topic: ${mqtt_smartheat_topic}/analog_244

  - id: smartheat_analog_245
    platform: smartheat
    address: 245
    state_topic: ${mqtt_smartheat_topic}/analog_245

  - id: smartheat_analog_246
    platform: smartheat
    address: 246
    state_topic: ${mqtt_smartheat_topic}/analog_246

  - id: smartheat_analog_247
    platform: smartheat
    address: 247
    state_topic: ${mqtt_smartheat_topic}/analog_247

  - id: smartheat_analog_248
    platform: smartheat
    address: 248
    state_topic: ${mqtt_smartheat_topic}/analog_248

  - id: smartheat_analog_249
    platform: smartheat
    address: 249
    state_topic: ${mqtt_smartheat_topic}/analog_249

  - id: smartheat_analog_250
    platform: smartheat
    address: 250
    state_topic: ${mqtt_smartheat_topic}/analog_250

  - id: smartheat_analog_251
    platform: smartheat
    address: 251
    state_topic: ${mqtt_smartheat_topic}/analog_251

  - id: smartheat_analog_252
    platform: smartheat
    address: 252
    state_topic: ${mqtt_smartheat_topic}/analog_252

  - id: smartheat_analog_253
    platform: smartheat
    address: 253
    state_topic: ${mqtt_smartheat_topic}/analog_253

  - id: smartheat_analog_254
    platform: smartheat
    address: 254
    state_topic: ${mqtt_smartheat_topic}/analog_254

  - id: smartheat_analog_255
    platform: smartheat
    address: 255
    state_topic: ${mqtt_smartheat_topic}/analog_255

  - id: smartheat_analog_256
    platform: smartheat
    address: 256
    state_topic: ${mqtt_smartheat_topic}/analog_256

  - id: smartheat_analog_257
    platform: smartheat
    address: 257
    state_topic: ${mqtt_smartheat_topic}/analog_257

  - id: smartheat_analog_258
    platform: smartheat
    address: 258
    state_topic: ${mqtt_smartheat_topic}/analog_258

  - id: smartheat_analog_259
    platform: smartheat
    address: 259
    state_topic: ${mqtt_smartheat_topic}/analog_259

  - id: smartheat_analog_260
    platform: smartheat
    address: 260
    state_topic: ${mqtt_smartheat_topic}/analog_260

  - id: smartheat_analog_261
    platform: smartheat
    address: 261
    state_topic: ${mqtt_smartheat_topic}/analog_261

# 262 -> R/W -> number

  - id: smartheat_analog_263
    platform: smartheat
    address: 263

  - id: smartheat_analog_264
    platform: smartheat
    address: 264
    state_topic: ${mqtt_smartheat_topic}/analog_264

# 265 -> R/W -> number

  - id: smartheat_analog_266
    platform: smartheat
    address: 266
    state_topic: ${mqtt_smartheat_topic}/analog_266

  - id: smartheat_analog_267
    platform: smartheat
    address: 267
    state_topic: ${mqtt_smartheat_topic}/analog_267

  - id: smartheat_analog_268
    platform: smartheat
    address: 268
    state_topic: ${mqtt_smartheat_topic}/analog_268

  - id: smartheat_analog_269
    platform: smartheat
    address: 269
    state_topic: ${mqtt_smartheat_topic}/analog_269

  - id: smartheat_analog_270
    platform: smartheat
    address: 270
    state_topic: ${mqtt_smartheat_topic}/analog_270

  - id: smartheat_analog_271
    platform: smartheat
    address: 271
    state_topic: ${mqtt_smartheat_topic}/analog_271

  - id: smartheat_analog_272
    platform: smartheat
    address: 272
    state_topic: ${mqtt_smartheat_topic}/analog_272

  - id: smartheat_analog_273
    platform: smartheat
    address: 273
    state_topic: ${mqtt_smartheat_topic}/analog_273

  - id: smartheat_analog_274
    platform: smartheat
    address: 274
    state_topic: ${mqtt_smartheat_topic}/analog_274

  - id: smartheat_analog_275
    platform: smartheat
    address: 275
    state_topic: ${mqtt_smartheat_topic}/analog_275

  - id: smartheat_analog_276
    platform: smartheat
    address: 276
    state_topic: ${mqtt_smartheat_topic}/analog_276

  - id: smartheat_analog_277
    platform: smartheat
    address: 277
    state_topic: ${mqtt_smartheat_topic}/analog_277

  - id: smartheat_analog_278
    platform: smartheat
    address: 278
    state_topic: ${mqtt_smartheat_topic}/analog_278

  - id: smartheat_analog_279
    platform: smartheat
    address: 279
    state_topic: ${mqtt_smartheat_topic}/analog_279

  - id: smartheat_analog_280
    platform: smartheat
    address: 280
    state_topic: ${mqtt_smartheat_topic}/analog_280

  - id: smartheat_analog_281
    platform: smartheat
    address: 281
    state_topic: ${mqtt_smartheat_topic}/analog_281

  - id: smartheat_analog_282
    platform: smartheat
    address: 282
    state_topic: ${mqtt_smartheat_topic}/analog_282

  - id: smartheat_analog_283
    platform: smartheat
    address: 283
    state_topic: ${mqtt_smartheat_topic}/analog_283

  - id: smartheat_analog_284
    platform: smartheat
    address: 284
    state_topic: ${mqtt_smartheat_topic}/analog_284

# 285-289 -> R/W -> number

```

### Switches, read/write

```yaml
switch:
  - id: smartheat_digital_26
    platform: smartheat
    address: 26
    state_topic: ${mqtt_smartheat_topic}/digital_26
    command_topic: ${mqtt_smartheat_topic}/digital_26/command

  - id: smartheat_digital_27
    platform: smartheat
    address: 27
    state_topic: ${mqtt_smartheat_topic}/digital_27
    command_topic: ${mqtt_smartheat_topic}/digital_27/command

  - id: smartheat_digital_29
    platform: smartheat
    address: 29
    state_topic: ${mqtt_smartheat_topic}/digital_29
    command_topic: ${mqtt_smartheat_topic}/digital_29/command

  - id: smartheat_digital_30
    platform: smartheat
    address: 30
    state_topic: ${mqtt_smartheat_topic}/digital_30
    command_topic: ${mqtt_smartheat_topic}/digital_30/command
```

### Numbers, read/write

```yaml
number:
  - id: smartheat_analog_1
    platform: smartheat
    address: 1
    state_topic: ${mqtt_smartheat_topic}/analog_1
    command_topic: ${mqtt_smartheat_topic}/analog_1/command

  - id: smartheat_analog_2
    platform: smartheat
    address: 2
    state_topic: ${mqtt_smartheat_topic}/analog_2
    command_topic: ${mqtt_smartheat_topic}/analog_2/command

  - id: smartheat_analog_3
    platform: smartheat
    address: 3
    state_topic: ${mqtt_smartheat_topic}/analog_3
    command_topic: ${mqtt_smartheat_topic}/analog_3/command

  - id: smartheat_analog_4
    platform: smartheat
    address: 4
    state_topic: ${mqtt_smartheat_topic}/analog_4
    command_topic: ${mqtt_smartheat_topic}/analog_4/command

  - id: smartheat_analog_5
    platform: smartheat
    address: 5
    state_topic: ${mqtt_smartheat_topic}/analog_5
    command_topic: ${mqtt_smartheat_topic}/analog_5/command

  - id: smartheat_analog_6
    platform: smartheat
    address: 6
    state_topic: ${mqtt_smartheat_topic}/analog_6
    command_topic: ${mqtt_smartheat_topic}/analog_6/command

  - id: smartheat_analog_57
    platform: smartheat
    address: 57
    state_topic: ${mqtt_smartheat_topic}/analog_57
    command_topic: ${mqtt_smartheat_topic}/analog_57/command

  - id: smartheat_analog_58
    platform: smartheat
    address: 58
    state_topic: ${mqtt_smartheat_topic}/analog_58
    command_topic: ${mqtt_smartheat_topic}/analog_58/command

  - id: smartheat_analog_59
    platform: smartheat
    address: 59
    state_topic: ${mqtt_smartheat_topic}/analog_59
    command_topic: ${mqtt_smartheat_topic}/analog_59/command

  - id: smartheat_analog_63
    platform: smartheat
    address: 63
    state_topic: ${mqtt_smartheat_topic}/analog_63
    command_topic: ${mqtt_smartheat_topic}/analog_63/command

  - id: smartheat_analog_64
    platform: smartheat
    address: 64
    state_topic: ${mqtt_smartheat_topic}/analog_64
    command_topic: ${mqtt_smartheat_topic}/analog_64/command

  - id: smartheat_analog_66
    platform: smartheat
    address: 66
    state_topic: ${mqtt_smartheat_topic}/analog_66
    command_topic: ${mqtt_smartheat_topic}/analog_66/command

  - id: smartheat_analog_67
    platform: smartheat
    address: 67
    state_topic: ${mqtt_smartheat_topic}/analog_67
    command_topic: ${mqtt_smartheat_topic}/analog_67/command

  - id: smartheat_analog_72
    platform: smartheat
    address: 72
    state_topic: ${mqtt_smartheat_topic}/analog_72
    command_topic: ${mqtt_smartheat_topic}/analog_72/command

  - id: smartheat_analog_73
    platform: smartheat
    address: 73
    state_topic: ${mqtt_smartheat_topic}/analog_73
    command_topic: ${mqtt_smartheat_topic}/analog_73/command

  - id: smartheat_analog_75
    platform: smartheat
    address: 75
    state_topic: ${mqtt_smartheat_topic}/analog_75
    command_topic: ${mqtt_smartheat_topic}/analog_75/command

  - id: smartheat_analog_76
    platform: smartheat
    address: 76
    state_topic: ${mqtt_smartheat_topic}/analog_76
    command_topic: ${mqtt_smartheat_topic}/analog_76/command

  - id: smartheat_analog_81
    platform: smartheat
    address: 81
    state_topic: ${mqtt_smartheat_topic}/analog_81
    command_topic: ${mqtt_smartheat_topic}/analog_81/command

  - id: smartheat_analog_82
    platform: smartheat
    address: 82
    state_topic: ${mqtt_smartheat_topic}/analog_82
    command_topic: ${mqtt_smartheat_topic}/analog_82/command

  - id: smartheat_analog_84
    platform: smartheat
    address: 84
    state_topic: ${mqtt_smartheat_topic}/analog_84
    command_topic: ${mqtt_smartheat_topic}/analog_84/command

  - id: smartheat_analog_85
    platform: smartheat
    address: 85
    state_topic: ${mqtt_smartheat_topic}/analog_85
    command_topic: ${mqtt_smartheat_topic}/analog_85/command

  - id: smartheat_analog_90
    platform: smartheat
    address: 90
    state_topic: ${mqtt_smartheat_topic}/analog_90
    command_topic: ${mqtt_smartheat_topic}/analog_90/command

  - id: smartheat_analog_91
    platform: smartheat
    address: 91
    state_topic: ${mqtt_smartheat_topic}/analog_91
    command_topic: ${mqtt_smartheat_topic}/analog_91/command

  - id: smartheat_analog_93
    platform: smartheat
    address: 93
    state_topic: ${mqtt_smartheat_topic}/analog_93
    command_topic: ${mqtt_smartheat_topic}/analog_93/command

  - id: smartheat_analog_94
    platform: smartheat
    address: 94
    state_topic: ${mqtt_smartheat_topic}/analog_95
    command_topic: ${mqtt_smartheat_topic}/analog_94/command

  - id: smartheat_analog_209
    platform: smartheat
    address: 209
    state_topic: ${mqtt_smartheat_topic}/analog_209
    command_topic: ${mqtt_smartheat_topic}/analog_209/command

  - id: smartheat_analog_210
    platform: smartheat
    address: 210
    state_topic: ${mqtt_smartheat_topic}/analog_210
    command_topic: ${mqtt_smartheat_topic}/analog_210/command

  - id: smartheat_analog_262
    platform: smartheat
    address: 262
    state_topic: ${mqtt_smartheat_topic}/analog_262
    command_topic: ${mqtt_smartheat_topic}/analog_262/command

  - id: smartheat_analog_265
    platform: smartheat
    address: 265
    state_topic: ${mqtt_smartheat_topic}/analog_265
    command_topic: ${mqtt_smartheat_topic}/analog_265/command

  - id: smartheat_analog_285
    platform: smartheat
    address: 285
    state_topic: ${mqtt_smartheat_topic}/analog_285
    command_topic: ${mqtt_smartheat_topic}/analog_285/command

  - id: smartheat_analog_286
    platform: smartheat
    address: 286
    state_topic: ${mqtt_smartheat_topic}/analog_286
    command_topic: ${mqtt_smartheat_topic}/analog_286/command

  - id: smartheat_analog_287
    platform: smartheat
    address: 287
    state_topic: ${mqtt_smartheat_topic}/analog_287
    command_topic: ${mqtt_smartheat_topic}/analog_287/command

  - id: smartheat_analog_288
    platform: smartheat
    address: 288
    state_topic: ${mqtt_smartheat_topic}/analog_288
    command_topic: ${mqtt_smartheat_topic}/analog_288/command

  - id: smartheat_analog_289
    platform: smartheat
    address: 289
    state_topic: ${mqtt_smartheat_topic}/analog_289
    command_topic: ${mqtt_smartheat_topic}/analog_289/command
```

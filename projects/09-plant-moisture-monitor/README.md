# Plant moisture monitor

Give one potted plant a simple dry-soil indicator.

**Time and effort** · 2-3 hours · Easy

**Prerequisites** · Read an analog voltage and identify LED polarity.

**Shared bench kit** · Original Raspberry Pi Pico (RP2040) with headers, USB data cable, breadboard, jumper wires, multimeter, and a computer with a serial terminal.

**Project parts** · 3.3 V-powered analog capacitive soil sensor with output at or below 3.3 V; LED; 330 ohm resistor.

## What you’ll learn

Capacitive soil sensor, analog input, hysteresis.

1. Measure dry and watered soil at the same depth.
2. Enter those values and check that drier soil reads lower in percent.
3. Watch the LED switch at different on and off thresholds.

## Wiring

Pin names are GPIO labels on the original Pico. Disconnect power before changing wiring.

| Connection | Wiring |
|---|---|
| Sensor | VCC to 3V3(OUT); GND to GND; analog output to GP26 |
| LED | GP15 through 330 ohm to anode; cathode to GND |

## Setup

1. Flash the [CircuitPython UF2](https://circuitpython.org/board/raspberry_pi_pico/) using BOOTSEL, then open the CIRCUITPY drive. See the [bench setup](../../README.md) for help.
2. The firmware uses only built-in CircuitPython modules.
3. After checking wiring, copy `code.py` to the CIRCUITPY root. Open the [USB serial console](https://learn.adafruit.com/welcome-to-circuitpython/kattni-connecting-to-the-serial-console) for logs and calibration. To replay startup output, press Ctrl+C, then Ctrl+D at the prompt.

## Build

1. Check the sensor's voltage range, then wire it and view the raw values over USB.
2. Mark a repeatable insertion depth below the sensor's electronics and insert it into the same potting soil you plan to monitor.
3. Record a reading when the soil needs watering. Water it, wait for drainage and equilibration, then record the watered reading.
4. Enter both calibration readings in DRY_RAW and WET_RAW. Choose an alert threshold and rerun the script.

## Bench test

Check that the LED changes in the expected direction as the soil dries. Repeat after watering to verify your calibration.

## Next experiment

Measure again at a different depth and compare how much that changes the reported moisture.

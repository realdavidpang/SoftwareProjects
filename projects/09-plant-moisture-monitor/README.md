# Plant moisture monitor

Give one potted plant a simple dry-soil indicator.

**Time and effort** · 2-3 hours · Easy

**Prerequisites** · Read an analog voltage and identify LED polarity.

**Shared bench kit** · Original Raspberry Pi Pico (RP2040) with headers, USB data cable, breadboard, jumper wires, multimeter, and a computer with a serial terminal.

**Project parts** · 3.3 V-powered analog capacitive soil sensor with output at or below 3.3 V; LED; 330 ohm resistor.

## What you’ll learn

Capacitive soil sensor, analog input, hysteresis.

- Measure dry and watered soil at the same depth. [Example](images/step-03.png)
- Enter those values and check that drier soil reads lower in percent. [Example](images/step-04.png)
- Watch the LED switch at different on and off thresholds. [Example](images/step-05.png)

## Wiring

Pin names are GPIO labels on the original Pico. Disconnect power before changing wiring.

| Connection | Wiring |
|---|---|
| Sensor | VCC to 3V3(OUT); GND to GND; analog output to GP26 |
| LED | GP15 through 330 ohm to anode; cathode to GND |

## Setup

1. Flash the [CircuitPython UF2](https://circuitpython.org/board/raspberry_pi_pico/) using BOOTSEL, then open the CIRCUITPY drive. See the [bench setup](../../README.md) for help.

   ![Flash CircuitPython on the original Pico. Hold BOOTSEL: Plug in the USB data cable. RPI-RP2: Copy the Pico UF2. CIRCUITPY: Wait for it to remount](../../images/board/step-01.png)

2. The firmware uses only built-in CircuitPython modules.

   ![This project uses built-in modules. CircuitPython installed: The modules are already on the board. CIRCUITPY root: Copy the project code.py. Ready to run: No library download needed](../../images/project-setup/step-01.png)

3. After checking wiring, copy `code.py` to the CIRCUITPY root. Open the [USB serial console](https://learn.adafruit.com/welcome-to-circuitpython/kattni-connecting-to-the-serial-console) for logs and calibration. To replay startup output, press Ctrl+C, then Ctrl+D at the prompt.

   ![Copy the starter and check serial output. After wiring: Reconnect the Pico. CIRCUITPY root: Copy code.py. USB serial: Ctrl+C then Ctrl+D restarts](../../images/project-setup/step-02.png)

## Build

1. Check the sensor's voltage range, then wire it and view the raw values over USB.

   ![Read the sensor on the correct voltage range. Pico 3V3(OUT) to Sensor VCC. Sensor GND to Pico GND. Analog out (≤ 3.3 V) to GP26](images/step-01.png)

2. Mark a repeatable insertion depth below the sensor's electronics and insert it into the same potting soil you plan to monitor.

   ![Mark a repeatable insertion depth. Keep the electronics above soil. Mark the sensor at the soil line. Repeat the same depth](images/step-02.png)

3. Record a reading when the soil needs watering. Water it, wait for drainage and equilibration, then record the watered reading.

   ![Record dry and watered readings. Dry soil raw       45000 / Watered soil raw   25000](images/step-03.png)

4. Enter both calibration readings in DRY_RAW and WET_RAW. Choose an alert threshold and rerun the script.

   ![Enter your sensor calibration. DRY_RAW   = 45000 / WET_RAW   = 25000 / ALERT_PCT = 25 / CLEAR_PCT = 30](images/step-04.png)

## Bench test

Check that the LED changes in the expected direction as the soil dries. Repeat after watering to verify your calibration.

![Test the LED before and after watering. Soil dries: LED turns on below 25%. Water and drain: Reading rises. Above 30%: LED turns off](images/step-05.png)

## Next experiment

Measure again at a different depth and compare how much that changes the reported moisture.

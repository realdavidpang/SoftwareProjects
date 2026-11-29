# USB-powered fan controller

Ventilate a warm electronics shelf with temperature-controlled airflow.

**Time and effort** · 3-5 hours · Moderate

**Prerequisites** · Read a transistor pinout and measure DC voltage.

**Shared bench kit** · Original Raspberry Pi Pico (RP2040) with headers, USB data cable, breadboard, jumper wires, multimeter, and a computer with a serial terminal.

**Project parts** · 5 V four-wire PWM fan rated for 25 kHz; regulated 5 V USB supply for fan; TMP36; 2N3904 NPN; 4.7 kilohm resistor; fan guard.

## What you’ll learn

TMP36, analog input, NPN transistor, 25 kHz PWM.

- Check the fan runs from its own 5 V supply. [Example](images/step-01.png)
- Warm the sensor and check its temperature reading rises. [Example](images/step-03.png)
- Watch the commanded speed climb and fall. [Example](images/step-05.png)

## Wiring

Pin names are GPIO labels on the original Pico. Disconnect power before changing wiring.

| Connection | Wiring |
|---|---|
| TMP36 | Vs to 3V3(OUT); Vout to GP26; GND to GND per package pinout |
| Fan supply | Fan +5 V to external 5 V; fan GND, supply GND and Pico GND together |
| PWM interface | GP15 via 4.7 kilohm to NPN base; emitter GND; collector fan PWM; tach unused |

## Setup

1. Flash the [CircuitPython UF2](https://circuitpython.org/board/raspberry_pi_pico/) using BOOTSEL, then open the CIRCUITPY drive. See the [bench setup](../../README.md) for help.

   ![Flash CircuitPython on the original Pico. Hold BOOTSEL: Plug in the USB data cable. RPI-RP2: Copy the Pico UF2. CIRCUITPY: Wait for it to remount](../../images/board/step-01.png)

2. The firmware uses only built-in CircuitPython modules.

   ![This project uses built-in modules. CircuitPython installed: The modules are already on the board. CIRCUITPY root: Copy the project code.py. Ready to run: No library download needed](../../images/project-setup/step-01.png)

3. After checking wiring, copy `code.py` to the CIRCUITPY root. Open the [USB serial console](https://learn.adafruit.com/welcome-to-circuitpython/kattni-connecting-to-the-serial-console) for logs and calibration. To replay startup output, press Ctrl+C, then Ctrl+D at the prompt.

   ![Copy the starter and check serial output. After wiring: Reconnect the Pico. CIRCUITPY root: Copy code.py. USB serial: Ctrl+C then Ctrl+D restarts](../../images/project-setup/step-02.png)

## Build

1. Identify the fan's power, ground, and PWM leads from its datasheet. Fit a guard and test the fan at full speed on its 5 V supply.

   ![Identify the fan wires before powering it. Fit the fan guard. Use the rated 5 V fan supply. Identify power, ground, PWM, and tach](images/step-01.png)

2. Wire the TMP36 and transistor with both supplies off. Check the transistor pinout and confirm the Pico has no direct connection to the fan PWM line.

   ![Connect the transistor and temperature sensor. GP15 to 4.7 kΩ to NPN base. Fan PWM to NPN collector. NPN emitter to Shared GND. TMP36 Vout to GP26](images/step-02.png)

3. Run the starter and check that ambient temperature looks plausible. Warm the TMP36 gently with your fingers.

   ![Warm the sensor and watch the readings. 22.3 C, fan command 30% / 25.2 C, fan command 38% / 28.1 C, fan command 59%](images/step-03.png)

4. Temporarily lower COOL_C and WARM_C if needed to see the fan change speed. Restore thresholds suited to the shelf.

   ![Check the speed range between thresholds. Example with COOL_C at 24 and WARM_C at 34.](images/step-04.png)

## Bench test

Verify the fan moves more air as temperature rises and slows smoothly when the sensor cools.

![Verify airflow responds in both directions. Warm the TMP36: Fan speeds up. Let it cool: Fan slows smoothly. At room temperature: Minimum speed still spins](images/step-05.png)

## Next experiment

Measure sensor placement effects by moving the TMP36 into and out of the fan's airflow.

## Reference

[PWM fan interface](https://cdn.noctua.at/media/Noctua_PWM_specifications_white_paper.pdf)

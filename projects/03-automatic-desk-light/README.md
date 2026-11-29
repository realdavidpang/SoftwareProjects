# Automatic desk light

Add a dim guide light to a dark desk or shelf.

**Time and effort** · 2-3 hours · Easy

**Prerequisites** · Identify resistor values and LED polarity.

**Shared bench kit** · Original Raspberry Pi Pico (RP2040) with headers, USB data cable, breadboard, jumper wires, multimeter, and a computer with a serial terminal.

**Project parts** · Photoresistor; 10 kilohm resistor; white or warm LED; 330 ohm resistor; paper diffuser.

## What you’ll learn

Photoresistor, voltage divider, analog input, PWM.

- Compare raw readings in bright light and shade. [Example](images/step-02.png)
- Set two calibration values and check the LED responds. [Example](images/step-03.png)
- Change smoothing and compare how quickly the LED reacts. [Example](images/step-05.png)

[Arduino Uno R3 variant and sketch](arduino/README.md)

## Wiring

Pin names are GPIO labels on the original Pico. Disconnect power before changing wiring.

| Connection | Wiring |
|---|---|
| Light divider | 3V3(OUT) to photoresistor, then GP26 junction, then 10 kilohm to GND |
| LED | GP15 through 330 ohm to anode; cathode to GND |

## Setup

1. Flash the [CircuitPython UF2](https://circuitpython.org/board/raspberry_pi_pico/) using BOOTSEL, then open the CIRCUITPY drive. See the [bench setup](../../README.md) for help.

   ![Flash CircuitPython on the original Pico. Hold BOOTSEL: Plug in the USB data cable. RPI-RP2: Copy the Pico UF2. CIRCUITPY: Wait for it to remount](../../images/board/step-01.png)

2. The firmware uses only built-in CircuitPython modules.

   ![This project uses built-in modules. CircuitPython installed: The modules are already on the board. CIRCUITPY root: Copy the project code.py. Ready to run: No library download needed](../../images/project-setup/step-01.png)

3. After checking wiring, copy `code.py` to the CIRCUITPY root. Open the [USB serial console](https://learn.adafruit.com/welcome-to-circuitpython/kattni-connecting-to-the-serial-console) for logs and calibration. To replay startup output, press Ctrl+C, then Ctrl+D at the prompt.

   ![Copy the starter and check serial output. After wiring: Reconnect the Pico. CIRCUITPY root: Copy code.py. USB serial: Ctrl+C then Ctrl+D restarts](../../images/project-setup/step-02.png)

## Build

1. Build the light divider and LED circuit. Aim the photoresistor toward the room and away from the LED.

   ![Build the light divider and LED circuit. 3V3(OUT) to Photoresistor to GP26 junction to 10 kΩ to GND. GP15 to 330 ohms to LED (anode to cathode) to GND](images/step-01.png)

2. Run the starter and observe raw sensor values in bright and dark conditions. A covered sensor should give a lower reading.

   ![Compare two sensor readings. Sensor covered: Raw reading is lower. Room light: Raw reading is higher](images/step-02.png)

3. Set DARK_RAW and BRIGHT_RAW to suit your room. Leave some distance between the values and test the LED again.

   ![Set your calibration endpoints. DARK_RAW = 7000 / BRIGHT_RAW = 45000](images/step-03.png)

4. Add a paper diffuser and position the sensor so the LED cannot shine directly onto it. Secure the divider and LED wires.

   ![Aim the sensor away from the LED. Photoresistor faces the room. Paper diffuser spreads LED light. Keep LED light off the sensor](images/step-04.png)

## Bench test

Cover the sensor to see the guide light brighten. Uncover it to see the LED dim smoothly without hunting.

![Watch brightness respond to a cover test. The output rises under cover and fades when uncovered.](images/step-05.png)

## Next experiment

Compare light output with and without smoothing, then tune the smoothing factor.

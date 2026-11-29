# Automatic desk light

Add a dim guide light to a dark desk or shelf.

**Time and effort** · 2-3 hours · Easy

**Prerequisites** · Identify resistor values and LED polarity.

**Shared bench kit** · Original Raspberry Pi Pico (RP2040) with headers, USB data cable, breadboard, jumper wires, multimeter, and a computer with a serial terminal.

**Project parts** · Photoresistor; 10 kilohm resistor; white or warm LED; 330 ohm resistor; paper diffuser.

## What you’ll learn

Photoresistor, voltage divider, analog input, PWM.

1. Compare raw readings in bright light and shade.
2. Set two calibration values and check the LED responds.
3. Change smoothing and compare how quickly the LED reacts.

[Arduino Uno R3 variant and sketch](arduino/README.md)

## Wiring

Pin names are GPIO labels on the original Pico. Disconnect power before changing wiring.

| Connection | Wiring |
|---|---|
| Light divider | 3V3(OUT) to photoresistor, then GP26 junction, then 10 kilohm to GND |
| LED | GP15 through 330 ohm to anode; cathode to GND |

## Setup

1. Flash the [CircuitPython UF2](https://circuitpython.org/board/raspberry_pi_pico/) using BOOTSEL, then open the CIRCUITPY drive. See the [bench setup](../../README.md) for help.
2. The firmware uses only built-in CircuitPython modules.
3. After checking wiring, copy `code.py` to the CIRCUITPY root. Open the [USB serial console](https://learn.adafruit.com/welcome-to-circuitpython/kattni-connecting-to-the-serial-console) for logs and calibration. To replay startup output, press Ctrl+C, then Ctrl+D at the prompt.

## Build

1. Build the light divider and LED circuit. Aim the photoresistor toward the room and away from the LED.
2. Run the starter and observe raw sensor values in bright and dark conditions. A covered sensor should give a lower reading.
3. Set DARK_RAW and BRIGHT_RAW to suit your room. Leave some distance between the values and test the LED again.
4. Add a paper diffuser and position the sensor so the LED cannot shine directly onto it. Secure the divider and LED wires.

## Bench test

Cover the sensor to see the guide light brighten. Uncover it to see the LED dim smoothly without hunting.

## Next experiment

Compare light output with and without smoothing, then tune the smoothing factor.

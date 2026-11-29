# Bottle-fill indicator

Light an LED when a hand-filled bottle reaches a target added mass.

**Time and effort** · 3-5 hours · Moderate

**Prerequisites** · Complete the scale calibration or understand tare and signed ADC counts.

**Shared bench kit** · Original Raspberry Pi Pico (RP2040) with headers, USB data cable, breadboard, jumper wires, multimeter, and a computer with a serial terminal.

**Project parts** · Four-wire bar load cell; 3.3 V Adafruit HX711 breakout; rigid base and platform, bolts and spacers; button; LED; 330 ohm resistor; splash tray; known mass.

## What you’ll learn

HX711, load cell, tare, threshold and hysteresis.

1. Calibrate with a known mass, then tare an empty bottle.
2. Add water and check the indicator near the target.
3. Remove enough mass to clear the indicator and test again.

## Wiring

Pin names are GPIO labels on the original Pico. Disconnect power before changing wiring.

| Connection | Wiring |
|---|---|
| Load cell and HX711 | Cell to E+/E- and A+/A- per datasheet; VIN to 3V3(OUT), GND to GND, DATA to GP6, SCK to GP7 |
| Tare button | GP2 to GND when pressed |
| LED | GP15 through 330 ohm to anode; cathode to GND |

## Setup

1. Flash the [CircuitPython UF2](https://circuitpython.org/board/raspberry_pi_pico/) using BOOTSEL, then open the CIRCUITPY drive. See the [bench setup](../../README.md) for help.
2. With the Pico connected, run `circup install adafruit_hx711` on your computer. With a manual install, copy those same modules from the matching Adafruit bundle into `CIRCUITPY/lib`.
3. After checking wiring, copy `code.py` to the CIRCUITPY root. Open the [USB serial console](https://learn.adafruit.com/welcome-to-circuitpython/kattni-connecting-to-the-serial-console) for logs and calibration. To replay startup output, press Ctrl+C, then Ctrl+D at the prompt.

## Build

1. Build or reuse the scale platform and wire the tare button and LED. Place a splash tray on the platform without letting it touch the base.
2. Calibrate COUNTS_PER_GRAM from the logged delta and a known mass. Leave the electronics where spilled water cannot reach them.
3. Set TARGET_G to your desired added mass. Put the empty bottle on the platform and press tare.
4. Add water by hand. Slow down close to the target and wait for the LED to light after the weight settles.

## Bench test

Tare again, then test with a known mass just below the target and another at least a few grams above it. The LED should turn on only for the latter.

## Next experiment

Compare the indicator response after a fast pour and after several small additions.

## Reference

[HX711 breakout](https://learn.adafruit.com/adafruit-hx711-24-bit-adc/circuitpython)

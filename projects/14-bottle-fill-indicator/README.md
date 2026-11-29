# Bottle-fill indicator

Light an LED when a hand-filled bottle reaches a target added mass.

**Time and effort** · 3-5 hours · Moderate

**Prerequisites** · Complete the scale calibration or understand tare and signed ADC counts.

**Shared bench kit** · Original Raspberry Pi Pico (RP2040) with headers, USB data cable, breadboard, jumper wires, multimeter, and a computer with a serial terminal.

**Project parts** · Four-wire bar load cell; 3.3 V Adafruit HX711 breakout; rigid base and platform, bolts and spacers; button; LED; 330 ohm resistor; splash tray; known mass.

## What you’ll learn

HX711, load cell, tare, threshold and hysteresis.

- Calibrate with a known mass, then tare an empty bottle. [Example](images/step-03.png)
- Add water and check the indicator near the target. [Example](images/step-04.png)
- Remove enough mass to clear the indicator and test again. [Example](images/step-05.png)

## Wiring

Pin names are GPIO labels on the original Pico. Disconnect power before changing wiring.

| Connection | Wiring |
|---|---|
| Load cell and HX711 | Cell to E+/E- and A+/A- per datasheet; VIN to 3V3(OUT), GND to GND, DATA to GP6, SCK to GP7 |
| Tare button | GP2 to GND when pressed |
| LED | GP15 through 330 ohm to anode; cathode to GND |

## Setup

1. Flash the [CircuitPython UF2](https://circuitpython.org/board/raspberry_pi_pico/) using BOOTSEL, then open the CIRCUITPY drive. See the [bench setup](../../README.md) for help.

   ![Flash CircuitPython on the original Pico. Hold BOOTSEL: Plug in the USB data cable. RPI-RP2: Copy the Pico UF2. CIRCUITPY: Wait for it to remount](../../images/board/step-01.png)

2. With the Pico connected, run `circup install adafruit_hx711` on your computer. With a manual install, copy those same modules from the matching Adafruit bundle into `CIRCUITPY/lib`.

   ![Install the project libraries. Project README: Find the library list. CIRCUITPY drive: Open or create lib. Matching bundle: Copy the required modules](../../images/board/step-02.png)

3. After checking wiring, copy `code.py` to the CIRCUITPY root. Open the [USB serial console](https://learn.adafruit.com/welcome-to-circuitpython/kattni-connecting-to-the-serial-console) for logs and calibration. To replay startup output, press Ctrl+C, then Ctrl+D at the prompt.

   ![Copy the starter and check serial output. After wiring: Reconnect the Pico. CIRCUITPY root: Copy code.py. USB serial: Ctrl+C then Ctrl+D restarts](../../images/project-setup/step-02.png)

## Build

1. Build or reuse the scale platform and wire the tare button and LED. Place a splash tray on the platform without letting it touch the base.

   ![Keep the splash tray on the weighing platform. Tray moves with the platform. Leave clearance from the fixed base. Keep electronics clear of spills](images/step-01.png)

2. Calibrate COUNTS_PER_GRAM from the logged delta and a known mass. Leave the electronics where spilled water cannot reach them.

   ![Calibrate using a known mass. Known mass       100 g / Raw delta       -25000 / COUNTS_PER_GRAM -250.0](images/step-02.png)

3. Set TARGET_G to your desired added mass. Put the empty bottle on the platform and press tare.

   ![Tare the empty bottle. TARGET_G: Example 250.0 g. Empty bottle: Place it on the platform. Press tare: Reading returns near zero](images/step-03.png)

4. Add water by hand. Slow down close to the target and wait for the LED to light after the weight settles.

   ![Slow the pour as you approach the target. Let the reading settle before checking the LED.](images/step-04.png)

## Bench test

Tare again, then test with a known mass just below the target and another at least a few grams above it. The LED should turn on only for the latter.

![Test on both sides of the target. Tare the platform: Clear the prior alert. 245 g: Example LED off. 255 g: Example LED on](images/step-05.png)

## Next experiment

Compare the indicator response after a fast pour and after several small additions.

## Reference

[HX711 breakout](https://learn.adafruit.com/adafruit-hx711-24-bit-adc/circuitpython)

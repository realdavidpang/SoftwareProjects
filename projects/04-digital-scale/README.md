# Digital coffee or parts scale

Weigh coffee beans, small hardware, or material for a workshop task.

**Time and effort** · 4-6 hours · Moderate

**Prerequisites** · Use a multimeter and drill or assemble a simple bolted fixture.

**Shared bench kit** · Original Raspberry Pi Pico (RP2040) with headers, USB data cable, breadboard, jumper wires, multimeter, and a computer with a serial terminal.

**Project parts** · Four-wire bar load cell; 3.3 V Adafruit HX711 breakout; 128x32 I2C SSD1306 OLED; tare button; bolts, spacers, rigid base and platform; known calibration mass.

## What you’ll learn

Strain gauge, HX711, OLED, tare and calibration.

1. With the platform empty, press tare and check the raw delta.
2. Use one reference mass to convert counts into grams.
3. Check a second mass and compare the center with the corners.

## Wiring

Pin names are GPIO labels on the original Pico. Disconnect power before changing wiring.

| Connection | Wiring |
|---|---|
| Load cell | Excitation +/- to E+/E-; signal +/- to A+/A- per cell datasheet |
| HX711 | VIN to 3V3(OUT); GND to GND; DATA to GP6; SCK to GP7 |
| OLED and tare | OLED VCC to 3V3(OUT), GND to GND, SDA GP4, SCL GP5; button GP2 to GND |

## Setup

1. Flash the [CircuitPython UF2](https://circuitpython.org/board/raspberry_pi_pico/) using BOOTSEL, then open the CIRCUITPY drive. See the [bench setup](../../README.md) for help.
2. With the Pico connected, run `circup install adafruit_hx711 adafruit_ssd1306 adafruit_framebuf adafruit_bus_device` on your computer. With a manual install, copy those same modules from the matching Adafruit bundle into `CIRCUITPY/lib`.
3. After checking wiring, copy `code.py` to the CIRCUITPY root. Open the [USB serial console](https://learn.adafruit.com/welcome-to-circuitpython/kattni-connecting-to-the-serial-console) for logs and calibration. To replay startup output, press Ctrl+C, then Ctrl+D at the prompt.

Copy [font5x8.bin](https://raw.githubusercontent.com/adafruit/Adafruit_CircuitPython_framebuf/main/examples/font5x8.bin) to the CIRCUITPY root beside code.py. The display must be a 128×32 I2C SSD1306 at 0x3C, or you can edit the address in the firmware.

## Build

1. Bolt one end of the bar to the base and the other end to the platform using spacers. Leave the flexible section clear and follow the cell's load arrow.
2. Wire the cell and electronics. Start with the platform empty and run the starter. Press tare and observe the raw delta near zero.
3. Put a known mass in the center and read the signed delta in serial. Set COUNTS_PER_GRAM to delta divided by mass in grams.
4. Reload with the platform empty, then tare and measure the reference again. Check a second known mass using the display.

## Bench test

Weigh the same object at the center and four corners. Record the spread and investigate any rubbing or twist in the platform.

## Next experiment

Add a low-profile overload stop that leaves clearance throughout the cell's normal deflection.

## Reference

[HX711 breakout](https://learn.adafruit.com/adafruit-hx711-24-bit-adc/circuitpython)

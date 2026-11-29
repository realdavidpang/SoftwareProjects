# Digital angle gauge

Measure relative tilt on a workbench jig or a small fixture.

**Time and effort** · 3-4 hours · Moderate

**Prerequisites** · Understand degrees and wire an I2C display.

**Shared bench kit** · Original Raspberry Pi Pico (RP2040) with headers, USB data cable, breadboard, jumper wires, multimeter, and a computer with a serial terminal.

**Project parts** · LIS3DH breakout; 128x32 I2C SSD1306 OLED; zero button; flat mounting plate; square or angle reference.

## What you’ll learn

LIS3DH, I2C OLED, accelerometer axes, angle math.

1. Tilt around one axis and watch the reading change.
2. Place the base on a reference surface and press zero.
3. Measure a known incline and return to zero.

## Wiring

Pin names are GPIO labels on the original Pico. Disconnect power before changing wiring.

| Connection | Wiring |
|---|---|
| I2C chain | Both SDA to GP4 and SCL to GP5; each VIN/VCC to 3V3(OUT), grounds to GND |
| LIS3DH address | For the Adafruit breakout leave SDO at default for 0x18 |
| Zero button | GP2 to GND when pressed |

## Setup

1. Flash the [CircuitPython UF2](https://circuitpython.org/board/raspberry_pi_pico/) using BOOTSEL, then open the CIRCUITPY drive. See the [bench setup](../../README.md) for help.
2. With the Pico connected, run `circup install adafruit_lis3dh adafruit_ssd1306 adafruit_framebuf adafruit_bus_device` on your computer. With a manual install, copy those same modules from the matching Adafruit bundle into `CIRCUITPY/lib`.
3. After checking wiring, copy `code.py` to the CIRCUITPY root. Open the [USB serial console](https://learn.adafruit.com/welcome-to-circuitpython/kattni-connecting-to-the-serial-console) for logs and calibration. To replay startup output, press Ctrl+C, then Ctrl+D at the prompt.

Copy [font5x8.bin](https://raw.githubusercontent.com/adafruit/Adafruit_CircuitPython_framebuf/main/examples/font5x8.bin) to the CIRCUITPY root beside code.py. The display must be a 128×32 I2C SSD1306 at 0x3C, or you can edit the address in the firmware.

## Build

1. Wire both devices on the same I2C bus and run the starter. Check that tilting the sensor around one axis changes the reading.
2. Fasten the sensor parallel to a flat base. Keep its printed X axis along the direction that rises when you tilt the base.
3. Set the base on your reference surface, wait for it to settle, and press zero. Use only one tilt axis for measurements.
4. Tilt the base against a known-angle fixture. Check the sign and repeatability and inspect the mount if readings vary.

## Bench test

Check zero again after returning to the reference. Measure the same incline three times and compare.

## Next experiment

Add a separate display for the other tilt axis.

## Reference

[LIS3DH breakout](https://learn.adafruit.com/adafruit-lis3dh-triple-axis-accelerometer-breakout/pinouts)

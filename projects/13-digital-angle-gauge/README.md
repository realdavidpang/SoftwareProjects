# Digital angle gauge

Measure relative tilt on a workbench jig or a small fixture.

**Time and effort** · 3-4 hours · Moderate

**Prerequisites** · Understand degrees and wire an I2C display.

**Shared bench kit** · Original Raspberry Pi Pico (RP2040) with headers, USB data cable, breadboard, jumper wires, multimeter, and a computer with a serial terminal.

**Project parts** · LIS3DH breakout; 128x32 I2C SSD1306 OLED; zero button; flat mounting plate; square or angle reference.

## What you’ll learn

LIS3DH, I2C OLED, accelerometer axes, angle math.

- Tilt around one axis and watch the reading change. [Example](images/step-01.png)
- Place the base on a reference surface and press zero. [Example](images/step-03.png)
- Measure a known incline and return to zero. [Example](images/step-04.png)

## Wiring

Pin names are GPIO labels on the original Pico. Disconnect power before changing wiring.

| Connection | Wiring |
|---|---|
| I2C chain | Both SDA to GP4 and SCL to GP5; each VIN/VCC to 3V3(OUT), grounds to GND |
| LIS3DH address | For the Adafruit breakout leave SDO at default for 0x18 |
| Zero button | GP2 to GND when pressed |

## Setup

1. Flash the [CircuitPython UF2](https://circuitpython.org/board/raspberry_pi_pico/) using BOOTSEL, then open the CIRCUITPY drive. See the [bench setup](../../README.md) for help.

   ![Flash CircuitPython on the original Pico. Hold BOOTSEL: Plug in the USB data cable. RPI-RP2: Copy the Pico UF2. CIRCUITPY: Wait for it to remount](../../images/board/step-01.png)

2. With the Pico connected, run `circup install adafruit_lis3dh adafruit_ssd1306 adafruit_framebuf adafruit_bus_device` on your computer. With a manual install, copy those same modules from the matching Adafruit bundle into `CIRCUITPY/lib`.

   ![Install the project libraries. Project README: Find the library list. CIRCUITPY drive: Open or create lib. Matching bundle: Copy the required modules](../../images/board/step-02.png)

3. After checking wiring, copy `code.py` to the CIRCUITPY root. Open the [USB serial console](https://learn.adafruit.com/welcome-to-circuitpython/kattni-connecting-to-the-serial-console) for logs and calibration. To replay startup output, press Ctrl+C, then Ctrl+D at the prompt.

   ![Copy the starter and check serial output. After wiring: Reconnect the Pico. CIRCUITPY root: Copy code.py. USB serial: Ctrl+C then Ctrl+D restarts](../../images/project-setup/step-02.png)

Copy [font5x8.bin](https://raw.githubusercontent.com/adafruit/Adafruit_CircuitPython_framebuf/main/examples/font5x8.bin) to the CIRCUITPY root beside code.py. The display must be a 128×32 I2C SSD1306 at 0x3C, or you can edit the address in the firmware.

## Build

1. Wire both devices on the same I2C bus and run the starter. Check that tilting the sensor around one axis changes the reading.

   ![Put the accelerometer and OLED on the same bus. GP4 SDA to OLED SDA to LIS3DH SDA. GP5 SCL to OLED SCL to LIS3DH SCL. 3V3(OUT) and GND to Both boards](images/step-01.png)

2. Fasten the sensor parallel to a flat base. Keep its printed X axis along the direction that rises when you tilt the base.

   ![Mount the accelerometer parallel to the base. Fasten the board flat. X axis points along the slope. Tilt around one axis](images/step-02.png)

3. Set the base on your reference surface, wait for it to settle, and press zero. Use only one tilt axis for measurements.

   ![Zero the gauge on a reference surface. Set on reference: Wait for the reading to settle. Press zero: Store the baseline. Check the OLED: About +0.0 deg](images/step-03.png)

4. Tilt the base against a known-angle fixture. Check the sign and repeatability and inspect the mount if readings vary.

   ![Compare to a known-angle fixture. Reference:    15.0 deg / Gauge:       +15.2 deg / Back on base: +0.1 deg](images/step-04.png)

## Bench test

Check zero again after returning to the reference. Measure the same incline three times and compare.

![Take three readings on the same incline. Trial 1: Example +15.1 deg. Trial 2: Example +15.2 deg. Trial 3: Example +15.1 deg](images/step-05.png)

## Next experiment

Add a separate display for the other tilt axis.

## Reference

[LIS3DH breakout](https://learn.adafruit.com/adafruit-lis3dh-triple-axis-accelerometer-breakout/pinouts)

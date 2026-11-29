# Digital coffee or parts scale

Weigh coffee beans, small hardware, or material for a workshop task.

**Time and effort** · 4-6 hours · Moderate

**Prerequisites** · Use a multimeter and drill or assemble a simple bolted fixture.

**Shared bench kit** · Original Raspberry Pi Pico (RP2040) with headers, USB data cable, breadboard, jumper wires, multimeter, and a computer with a serial terminal.

**Project parts** · Four-wire bar load cell; 3.3 V Adafruit HX711 breakout; 128x32 I2C SSD1306 OLED; tare button; bolts, spacers, rigid base and platform; known calibration mass.

## What you’ll learn

Strain gauge, HX711, OLED, tare and calibration.

- With the platform empty, press tare and check the raw delta. [Example](images/step-02.png)
- Use one reference mass to convert counts into grams. [Example](images/step-03.png)
- Check a second mass and compare the center with the corners. [Example](images/step-05.png)

## Wiring

Pin names are GPIO labels on the original Pico. Disconnect power before changing wiring.

| Connection | Wiring |
|---|---|
| Load cell | Excitation +/- to E+/E-; signal +/- to A+/A- per cell datasheet |
| HX711 | VIN to 3V3(OUT); GND to GND; DATA to GP6; SCK to GP7 |
| OLED and tare | OLED VCC to 3V3(OUT), GND to GND, SDA GP4, SCL GP5; button GP2 to GND |

## Setup

1. Flash the [CircuitPython UF2](https://circuitpython.org/board/raspberry_pi_pico/) using BOOTSEL, then open the CIRCUITPY drive. See the [bench setup](../../README.md) for help.

   ![Flash CircuitPython on the original Pico. Hold BOOTSEL: Plug in the USB data cable. RPI-RP2: Copy the Pico UF2. CIRCUITPY: Wait for it to remount](../../images/board/step-01.png)

2. With the Pico connected, run `circup install adafruit_hx711 adafruit_ssd1306 adafruit_framebuf adafruit_bus_device` on your computer. With a manual install, copy those same modules from the matching Adafruit bundle into `CIRCUITPY/lib`.

   ![Install the project libraries. Project README: Find the library list. CIRCUITPY drive: Open or create lib. Matching bundle: Copy the required modules](../../images/board/step-02.png)

3. After checking wiring, copy `code.py` to the CIRCUITPY root. Open the [USB serial console](https://learn.adafruit.com/welcome-to-circuitpython/kattni-connecting-to-the-serial-console) for logs and calibration. To replay startup output, press Ctrl+C, then Ctrl+D at the prompt.

   ![Copy the starter and check serial output. After wiring: Reconnect the Pico. CIRCUITPY root: Copy code.py. USB serial: Ctrl+C then Ctrl+D restarts](../../images/project-setup/step-02.png)

Copy [font5x8.bin](https://raw.githubusercontent.com/adafruit/Adafruit_CircuitPython_framebuf/main/examples/font5x8.bin) to the CIRCUITPY root beside code.py. The display must be a 128×32 I2C SSD1306 at 0x3C, or you can edit the address in the firmware.

## Build

1. Bolt one end of the bar to the base and the other end to the platform using spacers. Leave the flexible section clear and follow the cell's load arrow.

   ![Support each end of the load cell. Platform fixed to the moving end. Keep the flexible area clear. Base fixed at the opposite end](images/step-01.png)

2. Wire the cell and electronics. Start with the platform empty and run the starter. Press tare and observe the raw delta near zero.

   ![Connect the HX711, display, and tare switch. HX711 DATA to GP6. HX711 SCK to GP7. OLED SDA / SCL to GP4 / GP5. Tare switch to GP2 and GND](images/step-02.png)

3. Put a known mass in the center and read the signed delta in serial. Set COUNTS_PER_GRAM to delta divided by mass in grams.

   ![Calculate counts per gram from a known mass. Known mass = 100 g / Measured raw delta = -25000 / COUNTS_PER_GRAM = -250.0](images/step-03.png)

4. Reload with the platform empty, then tare and measure the reference again. Check a second known mass using the display.

   ![Tare, then check a second mass. Empty platform: Press tare. Reference weight: Check the calibration. Second known mass: Compare OLED to mass](images/step-04.png)

## Bench test

Weigh the same object at the center and four corners. Record the spread and investigate any rubbing or twist in the platform.

![Check center-to-corner repeatability. Center the first reading. Move one mass to all four corners. Record any spread in grams](images/step-05.png)

## Next experiment

Add a low-profile overload stop that leaves clearance throughout the cell's normal deflection.

## Reference

[HX711 breakout](https://learn.adafruit.com/adafruit-hx711-24-bit-adc/circuitpython)

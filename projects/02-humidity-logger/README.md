# Humidity logger

Track conditions in a closet, workshop, or filament storage box.

**Time and effort** · 2-3 hours · Easy

**Prerequisites** · Open a USB serial terminal and understand a four-wire sensor connection.

**Shared bench kit** · Original Raspberry Pi Pico (RP2040) with headers, USB data cable, breadboard, jumper wires, multimeter, and a computer with a serial terminal.

**Project parts** · Adafruit SHT31-D I2C breakout; vented box or mounting stand.

## What you’ll learn

SHT31-D, I2C, USB serial, CSV.

- Check for one plausible temperature and humidity row. [Example](images/step-01.png)
- Cup a hand near the sensor and watch humidity change. [Example](images/step-02.png)
- Capture 15 minutes and check the time column advances. [Example](images/step-03.png)

## Wiring

Pin names are GPIO labels on the original Pico. Disconnect power before changing wiring.

| Connection | Wiring |
|---|---|
| Sensor power | VIN to 3V3(OUT); GND to GND |
| I2C data | SDA to GP4 |
| I2C clock | SCL to GP5 |

## Setup

1. Flash the [CircuitPython UF2](https://circuitpython.org/board/raspberry_pi_pico/) using BOOTSEL, then open the CIRCUITPY drive. See the [bench setup](../../README.md) for help.

   ![Flash CircuitPython on the original Pico. Hold BOOTSEL: Plug in the USB data cable. RPI-RP2: Copy the Pico UF2. CIRCUITPY: Wait for it to remount](../../images/board/step-01.png)

2. With the Pico connected, run `circup install adafruit_sht31d adafruit_bus_device` on your computer. With a manual install, copy those same modules from the matching Adafruit bundle into `CIRCUITPY/lib`.

   ![Install the project libraries. Project README: Find the library list. CIRCUITPY drive: Open or create lib. Matching bundle: Copy the required modules](../../images/board/step-02.png)

3. After checking wiring, copy `code.py` to the CIRCUITPY root. Open the [USB serial console](https://learn.adafruit.com/welcome-to-circuitpython/kattni-connecting-to-the-serial-console) for logs and calibration. To replay startup output, press Ctrl+C, then Ctrl+D at the prompt.

   ![Copy the starter and check serial output. After wiring: Reconnect the Pico. CIRCUITPY root: Copy code.py. USB serial: Ctrl+C then Ctrl+D restarts](../../images/project-setup/step-02.png)

## Build

1. Wire the breakout and start the script. Check for a CSV header and new temperature and humidity rows in the serial console.

   ![Check for valid CSV rows. elapsed_s,temperature_c,humidity_pct / 0.0,22.30,44.10 / 10.0,22.35,44.30 / 20.0,22.35,44.40](images/step-01.png)

2. Leave the sensor in room air for a few minutes. Cup your hand near it and watch the humidity respond, then let it settle.

   ![Watch humidity rise and settle. Example response when a hand is nearby.](images/step-02.png)

3. Open your terminal's logging or capture option before moving the sensor to its intended location. Record for at least 15 minutes.

   ![Capture a 15-minute sample. USB serial: Start capture first. 15 minutes: Keep the Pico powered. CSV capture: Save and label the location](images/step-03.png)

4. Mount the sensor with air access, away from direct water, sunlight, and the Pico's heat. Run another capture in the final position.

   ![Mount the sensor where air can reach it. Leave vent openings clear. Keep the sensor off the warm Pico. Avoid direct sun and splashes](images/step-04.png)

## Bench test

Compare readings from two locations. The elapsed time should increase and humidity should recover after you remove your hand.

![Compare captures from two locations. elapsed_s,temperature_c,humidity_pct / 0.0,22.30,44.10 / 10.0,22.35,44.30 / 20.0,22.35,44.40](images/step-05.png)

## Next experiment

Change the sample interval to 60 seconds and chart an overnight capture.

## Reference

[SHT31-D breakout](https://learn.adafruit.com/adafruit-sht31-d-temperature-and-humidity-sensor-breakout)

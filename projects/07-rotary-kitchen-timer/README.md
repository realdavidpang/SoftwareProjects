# Rotary-dial kitchen timer

Set a countertop timer with one knob and get an audible finish alert.

**Time and effort** · 3-4 hours · Moderate

**Prerequisites** · Wire a switch with a pull-up and identify an I2C breakout.

**Shared bench kit** · Original Raspberry Pi Pico (RP2040) with headers, USB data cable, breadboard, jumper wires, multimeter, and a computer with a serial terminal.

**Project parts** · Mechanical quadrature encoder with push switch; 128x32 I2C SSD1306 OLED; passive piezo disc; 220 ohm resistor.

## What you’ll learn

Quadrature encoder, I2C OLED, timer states.

- Turn the knob one click and check for a five-second change. [Example](images/step-02.png)
- Set ten seconds and follow the countdown to the alert. [Example](images/step-03.png)
- Try canceling mid-count and acknowledging a finished alarm. [Example](images/step-04.png)

## Wiring

Pin names are GPIO labels on the original Pico. Disconnect power before changing wiring.

| Connection | Wiring |
|---|---|
| Encoder | A to GP8, B to GP9, common to GND; switch GP2 to GND |
| OLED | VCC to 3V3(OUT); GND to GND; SDA GP4; SCL GP5 |
| Passive piezo disc | GP14 through 220 ohm to +; other lead to GND |

## Setup

1. Flash the [CircuitPython UF2](https://circuitpython.org/board/raspberry_pi_pico/) using BOOTSEL, then open the CIRCUITPY drive. See the [bench setup](../../README.md) for help.

   ![Flash CircuitPython on the original Pico. Hold BOOTSEL: Plug in the USB data cable. RPI-RP2: Copy the Pico UF2. CIRCUITPY: Wait for it to remount](../../images/board/step-01.png)

2. With the Pico connected, run `circup install adafruit_ssd1306 adafruit_framebuf adafruit_bus_device` on your computer. With a manual install, copy those same modules from the matching Adafruit bundle into `CIRCUITPY/lib`.

   ![Install the project libraries. Project README: Find the library list. CIRCUITPY drive: Open or create lib. Matching bundle: Copy the required modules](../../images/board/step-02.png)

3. After checking wiring, copy `code.py` to the CIRCUITPY root. Open the [USB serial console](https://learn.adafruit.com/welcome-to-circuitpython/kattni-connecting-to-the-serial-console) for logs and calibration. To replay startup output, press Ctrl+C, then Ctrl+D at the prompt.

   ![Copy the starter and check serial output. After wiring: Reconnect the Pico. CIRCUITPY root: Copy code.py. USB serial: Ctrl+C then Ctrl+D restarts](../../images/project-setup/step-02.png)

Copy [font5x8.bin](https://raw.githubusercontent.com/adafruit/Adafruit_CircuitPython_framebuf/main/examples/font5x8.bin) to the CIRCUITPY root beside code.py. The display must be a 128×32 I2C SSD1306 at 0x3C, or you can edit the address in the firmware.

## Build

1. Wire the encoder and display. Turn one detent at a time and check that each changes the time by five seconds.

   ![Connect the encoder and OLED. Encoder A / B to GP8 / GP9. Encoder common to GND. OLED SDA / SCL to GP4 / GP5. Knob switch to GP2 and GND](images/step-01.png)

2. Swap A and B if clockwise decreases the value. If a detent skips, check the encoder's counts per detent and adjust ENCODER_DIVISOR.

   ![Check direction and one-click increments. Clockwise click: Expected +5 seconds. If reversed: Swap A and B. If counts skip: Check ENCODER_DIVISOR](images/step-02.png)

3. Add the piezo. Set 10 seconds and press the knob. It should count down and sound at zero.

   ![Test a ten-second countdown. SET 00:10: Press the knob. RUN 00:09: Watch the seconds tick down. DONE 00:00: Piezo sounds](images/step-03.png)

4. Press during a running countdown to cancel and return to the set time. Press after an alert to acknowledge it.

   ![Test cancel and acknowledge. Press in RUN: Cancel to SET. Press in DONE: Silence and return to SET](images/step-04.png)

## Bench test

Compare a 60-second run against a stopwatch and verify a long button press causes only one action.

![Compare against a stopwatch. Set 60 seconds: Start both together. At zero: Alarm matches stopwatch. Hold the knob: One action only](images/step-05.png)

## Next experiment

Add preset durations for recurring tasks.

## Reference

[Rotary encoder API](https://docs.circuitpython.org/en/latest/shared-bindings/rotaryio/)

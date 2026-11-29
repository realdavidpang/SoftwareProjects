# Rotary-dial kitchen timer

Set a countertop timer with one knob and get an audible finish alert.

**Time and effort** · 3-4 hours · Moderate

**Prerequisites** · Wire a switch with a pull-up and identify an I2C breakout.

**Shared bench kit** · Original Raspberry Pi Pico (RP2040) with headers, USB data cable, breadboard, jumper wires, multimeter, and a computer with a serial terminal.

**Project parts** · Mechanical quadrature encoder with push switch; 128x32 I2C SSD1306 OLED; passive piezo disc; 220 ohm resistor.

## What you’ll learn

Quadrature encoder, I2C OLED, timer states.

1. Turn the knob one click and check for a five-second change.
2. Set ten seconds and follow the countdown to the alert.
3. Try canceling mid-count and acknowledging a finished alarm.

## Wiring

Pin names are GPIO labels on the original Pico. Disconnect power before changing wiring.

| Connection | Wiring |
|---|---|
| Encoder | A to GP8, B to GP9, common to GND; switch GP2 to GND |
| OLED | VCC to 3V3(OUT); GND to GND; SDA GP4; SCL GP5 |
| Passive piezo disc | GP14 through 220 ohm to +; other lead to GND |

## Setup

1. Flash the [CircuitPython UF2](https://circuitpython.org/board/raspberry_pi_pico/) using BOOTSEL, then open the CIRCUITPY drive. See the [bench setup](../../README.md) for help.
2. With the Pico connected, run `circup install adafruit_ssd1306 adafruit_framebuf adafruit_bus_device` on your computer. With a manual install, copy those same modules from the matching Adafruit bundle into `CIRCUITPY/lib`.
3. After checking wiring, copy `code.py` to the CIRCUITPY root. Open the [USB serial console](https://learn.adafruit.com/welcome-to-circuitpython/kattni-connecting-to-the-serial-console) for logs and calibration. To replay startup output, press Ctrl+C, then Ctrl+D at the prompt.

Copy [font5x8.bin](https://raw.githubusercontent.com/adafruit/Adafruit_CircuitPython_framebuf/main/examples/font5x8.bin) to the CIRCUITPY root beside code.py. The display must be a 128×32 I2C SSD1306 at 0x3C, or you can edit the address in the firmware.

## Build

1. Wire the encoder and display. Turn one detent at a time and check that each changes the time by five seconds.
2. Swap A and B if clockwise decreases the value. If a detent skips, check the encoder's counts per detent and adjust ENCODER_DIVISOR.
3. Add the piezo. Set 10 seconds and press the knob. It should count down and sound at zero.
4. Press during a running countdown to cancel and return to the set time. Press after an alert to acknowledge it.

## Bench test

Compare a 60-second run against a stopwatch and verify a long button press causes only one action.

## Next experiment

Add preset durations for recurring tasks.

## Reference

[Rotary encoder API](https://docs.circuitpython.org/en/latest/shared-bindings/rotaryio/)

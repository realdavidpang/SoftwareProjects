# Motorized camera turntable

Index a lightweight object through repeatable angles for product photos.

**Time and effort** · 5-8 hours · Involved

**Prerequisites** · Read a motor driver pinout and assemble a centered platform.

**Shared bench kit** · Original Raspberry Pi Pico (RP2040) with headers, USB data cable, breadboard, jumper wires, multimeter, and a computer with a serial terminal.

**Project parts** · 5 V 28BYJ-48 stepper; 3.3 V-input-compatible ULN2003 driver board; regulated external 5 V supply; momentary button; lightweight platform and turntable bearing.

## What you’ll learn

28BYJ-48 stepper, ULN2003, half-stepping, bearings.

1. Test one indexed move with the motor unloaded.
2. Fit the platform and check a full revolution against a mark.
3. Take a photo at each stop and compare the framing.

## Wiring

Pin names are GPIO labels on the original Pico. Disconnect power before changing wiring.

| Connection | Wiring |
|---|---|
| Driver inputs | IN1 to GP10; IN2 to GP11; IN3 to GP12; IN4 to GP13 |
| Motor power | Driver + to external 5 V; driver, supply and Pico grounds connected; motor plugs into driver |
| Advance button | GP2 to GND when pressed |

## Setup

1. Flash the [CircuitPython UF2](https://circuitpython.org/board/raspberry_pi_pico/) using BOOTSEL, then open the CIRCUITPY drive. See the [bench setup](../../README.md) for help.
2. The firmware uses only built-in CircuitPython modules.
3. After checking wiring, copy `code.py` to the CIRCUITPY root. Open the [USB serial console](https://learn.adafruit.com/welcome-to-circuitpython/kattni-connecting-to-the-serial-console) for logs and calibration. To replay startup output, press Ctrl+C, then Ctrl+D at the prompt.

## Build

1. Wire the driver and mark the motor shaft. With the motor unloaded, press the button once and watch the motor move one increment.
2. Add a bearing-supported platform with a centered drive coupler. Keep the object weight on the bearing so it is supported independently of the motor shaft.
3. Start with 12 stations. Mark your reference point, press 12 times, and adjust STEPS_PER_REV if the platform misses the original mark.
4. Place a light object at the center and take one picture after each stop. Keep the camera and lighting fixed.

## Bench test

Repeat one full revolution. Check end alignment and compare framing of successive photos.

## Next experiment

Add a home sensor to recover the starting position after a reset.

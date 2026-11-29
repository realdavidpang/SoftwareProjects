# Timed parts dispenser

Drop a portion of uniform beads or washers into a tray at set intervals.

**Time and effort** · 3-6 hours · Moderate

**Prerequisites** · Assemble a simple linkage and wire a separately powered servo.

**Shared bench kit** · Original Raspberry Pi Pico (RP2040) with headers, USB data cable, breadboard, jumper wires, multimeter, and a computer with a serial terminal.

**Project parts** · 5 V positional micro servo accepting 3.3 V control; 5 V supply rated for stall current; button; cardboard hopper and gate; uniform test pieces.

## What you’ll learn

Servo PWM, timed state changes, gravity feed.

1. Move the gate by hand to find its usable travel.
2. Run a single opening and observe how many pieces fall.
3. Enable repeated portions, then stop and check that the gate closes.

## Wiring

Pin names are GPIO labels on the original Pico. Disconnect power before changing wiring.

| Connection | Wiring |
|---|---|
| Servo | Signal GP15; + to external 5 V; servo, supply and Pico grounds connected |
| Enable button | GP2 to GND when pressed |

## Setup

1. Flash the [CircuitPython UF2](https://circuitpython.org/board/raspberry_pi_pico/) using BOOTSEL, then open the CIRCUITPY drive. See the [bench setup](../../README.md) for help.
2. The firmware uses only built-in CircuitPython modules.
3. After checking wiring, copy `code.py` to the CIRCUITPY root. Open the [USB serial console](https://learn.adafruit.com/welcome-to-circuitpython/kattni-connecting-to-the-serial-console) for logs and calibration. To replay startup output, press Ctrl+C, then Ctrl+D at the prompt.

## Build

1. Build a cardboard hopper with a sliding or hinged gate. Move it by hand to find how far it must open.
2. Bench-test the servo unloaded and set the open and closed pulse widths. Turn off external power before fitting the linkage.
3. Start with a handful of pieces and place a tray under the gate. Press the button to enable dispensing. The first pulse should start at once.
4. Adjust OPEN_S and the gate opening to tune the portion. Press the button while running to stop and close the gate.

## Bench test

Run five timed portions and count the pieces in each one. Observe where pieces bridge or jam and adjust the hopper shape.

## Next experiment

Add a removable insert to try different opening shapes without rebuilding the whole hopper.

## Reference

[Servo wiring](https://learn.adafruit.com/using-servos-with-circuitpython/hardware)

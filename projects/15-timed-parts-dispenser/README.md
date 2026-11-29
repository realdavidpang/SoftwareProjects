# Timed parts dispenser

Drop a portion of uniform beads or washers into a tray at set intervals.

**Time and effort** · 3-6 hours · Moderate

**Prerequisites** · Assemble a simple linkage and wire a separately powered servo.

**Shared bench kit** · Original Raspberry Pi Pico (RP2040) with headers, USB data cable, breadboard, jumper wires, multimeter, and a computer with a serial terminal.

**Project parts** · 5 V positional micro servo accepting 3.3 V control; 5 V supply rated for stall current; button; cardboard hopper and gate; uniform test pieces.

## What you’ll learn

Servo PWM, timed state changes, gravity feed.

- Move the gate by hand to find its usable travel. [Example](images/step-01.png)
- Run a single opening and observe how many pieces fall. [Example](images/step-03.png)
- Enable repeated portions, then stop and check that the gate closes. [Example](images/step-04.png)

## Wiring

Pin names are GPIO labels on the original Pico. Disconnect power before changing wiring.

| Connection | Wiring |
|---|---|
| Servo | Signal GP15; + to external 5 V; servo, supply and Pico grounds connected |
| Enable button | GP2 to GND when pressed |

## Setup

1. Flash the [CircuitPython UF2](https://circuitpython.org/board/raspberry_pi_pico/) using BOOTSEL, then open the CIRCUITPY drive. See the [bench setup](../../README.md) for help.

   ![Flash CircuitPython on the original Pico. Hold BOOTSEL: Plug in the USB data cable. RPI-RP2: Copy the Pico UF2. CIRCUITPY: Wait for it to remount](../../images/board/step-01.png)

2. The firmware uses only built-in CircuitPython modules.

   ![This project uses built-in modules. CircuitPython installed: The modules are already on the board. CIRCUITPY root: Copy the project code.py. Ready to run: No library download needed](../../images/project-setup/step-01.png)

3. After checking wiring, copy `code.py` to the CIRCUITPY root. Open the [USB serial console](https://learn.adafruit.com/welcome-to-circuitpython/kattni-connecting-to-the-serial-console) for logs and calibration. To replay startup output, press Ctrl+C, then Ctrl+D at the prompt.

   ![Copy the starter and check serial output. After wiring: Reconnect the Pico. CIRCUITPY root: Copy code.py. USB serial: Ctrl+C then Ctrl+D restarts](../../images/project-setup/step-02.png)

## Build

1. Build a cardboard hopper with a sliding or hinged gate. Move it by hand to find how far it must open.

   ![Move the gate by hand first. Fill the hopper with a few parts. Check open and closed travel by hand. Place a tray below](images/step-01.png)

2. Bench-test the servo unloaded and set the open and closed pulse widths. Turn off external power before fitting the linkage.

   ![Set servo travel before adding the linkage. CLOSED_US = 1300 / OPEN_US   = 1700 / Bench check: horn moves freely](images/step-02.png)

3. Start with a handful of pieces and place a tray under the gate. Press the button to enable dispensing. The first pulse should start at once.

   ![Watch the first portion fall. Load a few pieces: Put a tray underneath. Press enable: First pulse starts now. Gate closes: Parts stop falling](images/step-03.png)

4. Adjust OPEN_S and the gate opening to tune the portion. Press the button while running to stop and close the gate.

   ![Tune the portion and check stop behavior. OPEN_S: Start at 0.35 seconds. Count one portion: Adjust opening if needed. Press stop: Gate closes](images/step-04.png)

## Bench test

Run five timed portions and count the pieces in each one. Observe where pieces bridge or jam and adjust the hopper shape.

![Record portions across five runs. Run    1  2  3  4  5 / Count  5  5  4  5  5](images/step-05.png)

## Next experiment

Add a removable insert to try different opening shapes without rebuilding the whole hopper.

## Reference

[Servo wiring](https://learn.adafruit.com/using-servos-with-circuitpython/hardware)

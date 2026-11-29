# Water leak alarm

Get a local audible alert under a sink when moisture bridges a pair of probes.

**Time and effort** · 2-3 hours · Easy

**Prerequisites** · Identify breadboard rails and use a multimeter to check continuity.

**Shared bench kit** · Original Raspberry Pi Pico (RP2040) with headers, USB data cable, breadboard, jumper wires, multimeter, and a computer with a serial terminal.

**Project parts** · Two stainless screws or probe electrodes; 10 kilohm and 100 kilohm resistors; passive piezo disc; 220 ohm resistor; plastic tray.

## What you’ll learn

Conductivity probes, analog input, threshold, piezo.

1. Record a dry value and a tap-water value.
2. Set a threshold between them and trigger the tone.
3. Dry the probes and verify that the tone clears.

## Wiring

Pin names are GPIO labels on the original Pico. Disconnect power before changing wiring.

| Connection | Wiring |
|---|---|
| Excitation | GP10 through 10 kilohm to probe 1 |
| Sense | Probe 2 to GP26; 100 kilohm from GP26 to GND |
| Passive piezo disc | GP14 through 220 ohm to +; other lead to GND |

## Setup

1. Flash the [CircuitPython UF2](https://circuitpython.org/board/raspberry_pi_pico/) using BOOTSEL, then open the CIRCUITPY drive. See the [bench setup](../../README.md) for help.
2. The firmware uses only built-in CircuitPython modules.
3. After checking wiring, copy `code.py` to the CIRCUITPY root. Open the [USB serial console](https://learn.adafruit.com/welcome-to-circuitpython/kattni-connecting-to-the-serial-console) for logs and calibration. To replay startup output, press Ctrl+C, then Ctrl+D at the prompt.

## Build

1. Mount two probe electrodes a few millimeters apart on a plastic support at tray level. Keep the board and USB connection above the tray.
2. Wire the divider and run the starter. Record the dry reading, then bridge the probes with a drop of tap water.
3. Compare wet and dry readings and adjust WET_RAW if they are clearly separated. Retest with the kind of water you expect to detect.
4. Check that three consecutive wet samples sound the piezo. Wipe the probes to dry them and make sure the alarm clears.

## Bench test

Run three wet-dry trials in the installation position. Inspect whether a puddle can reach and bridge both electrodes.

## Next experiment

Change the firmware so an alarm stays latched until you press reset.

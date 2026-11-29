# Workbench parts counter

Count screws, washers, or dowels passing through a simple chute.

**Time and effort** · 3-5 hours · Moderate

**Prerequisites** · Use a digital input and build a quick cardboard fixture.

**Shared bench kit** · Original Raspberry Pi Pico (RP2040) with headers, USB data cable, breadboard, jumper wires, multimeter, and a computer with a serial terminal.

**Project parts** · 3.3 V-capable IR break-beam pair with open-collector receiver; cardboard chute; tape or brackets.

## What you’ll learn

IR break beam, open-collector input, pulse timing.

1. Block and clear the beam by hand.
2. Drop one part and confirm it counts once.
3. Drop 20 parts and adjust alignment if the count differs.

## Wiring

Pin names are GPIO labels on the original Pico. Disconnect power before changing wiring.

| Connection | Wiring |
|---|---|
| Emitter | VCC to 3V3(OUT); GND to GND |
| Receiver | VCC to 3V3(OUT); GND to GND; output to GP2 with internal pull-up |

## Setup

1. Flash the [CircuitPython UF2](https://circuitpython.org/board/raspberry_pi_pico/) using BOOTSEL, then open the CIRCUITPY drive. See the [bench setup](../../README.md) for help.
2. The firmware uses only built-in CircuitPython modules.
3. After checking wiring, copy `code.py` to the CIRCUITPY root. Open the [USB serial console](https://learn.adafruit.com/welcome-to-circuitpython/kattni-connecting-to-the-serial-console) for logs and calibration. To replay startup output, press Ctrl+C, then Ctrl+D at the prompt.

## Build

1. Power the emitter and receiver and face them toward each other. Run the starter and interrupt the beam slowly by hand.
2. Position the pair across a cardboard chute so each falling part crosses the light path. Narrow the tip to guide one part at a time.
3. Drop individual parts. Adjust the beam height or chute angle if a part slips past unseen or bounces back through.
4. Adjust MIN_BLOCK_S and REARM_S only after the geometry works. Give parts enough spacing for the beam to clear between them.

## Bench test

Drop a known batch of 20 and compare the count. Repeat with the smallest parts you plan to count.

## Next experiment

Try longer chutes or add a second beam to measure travel time.

## Reference

[IR break-beam pair](https://learn.adafruit.com/ir-breakbeam-sensors)

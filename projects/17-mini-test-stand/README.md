# Mini test stand

Exercise a button, small hinge, or latch and log missed cycles.

**Time and effort** · 5-8 hours · Involved

**Prerequisites** · Build a rigid fixture, wire a microswitch, and tune a servo linkage.

**Shared bench kit** · Original Raspberry Pi Pico (RP2040) with headers, USB data cable, breadboard, jumper wires, multimeter, and a computer with a serial terminal.

**Project parts** · 5 V positional micro servo accepting 3.3 V control; 5 V supply rated for stall current; lever microswitch; start/stop button; rigid fixture, horn and soft linkage.

## What you’ll learn

Servo, microswitch, state machine, CSV fault log.

1. Set servo travel unloaded and confirm switch action by hand.
2. Run three cycles and match the physical and logged counts.
3. Move the switch out of reach to check the fault and stop behavior.

## Wiring

Pin names are GPIO labels on the original Pico. Disconnect power before changing wiring.

| Connection | Wiring |
|---|---|
| Servo | Signal GP15; + to external 5 V; servo, supply and Pico grounds connected |
| Feedback switch | COM to GND; NO to GP3 |
| Start / stop | Momentary button from GP2 to GND |

## Setup

1. Flash the [CircuitPython UF2](https://circuitpython.org/board/raspberry_pi_pico/) using BOOTSEL, then open the CIRCUITPY drive. See the [bench setup](../../README.md) for help.
2. The firmware uses only built-in CircuitPython modules.
3. After checking wiring, copy `code.py` to the CIRCUITPY root. Open the [USB serial console](https://learn.adafruit.com/welcome-to-circuitpython/kattni-connecting-to-the-serial-console) for logs and calibration. To replay startup output, press Ctrl+C, then Ctrl+D at the prompt.

## Build

1. Build a rigid fixture with a low-force linkage. Set both servo positions unloaded first and keep hands clear during movement.
2. Position the feedback switch so the specimen triggers it at the end of normal travel. At rest the switch must be open.
3. Set MAX_CYCLES to 3 for bring-up. Press start and watch the serial CSV show one completed cycle per verified press and release.
4. With the mechanism stationary, shift the switch out of reach. Start again and check that the tester logs a fault and returns the servo to rest.

## Bench test

Restore alignment and run ten cycles. Confirm the physical movement, logged count, and start/stop behavior agree.

## Next experiment

Use a counterweight or spring to reduce side loads, then compare fault rates between fixture designs.

## Reference

[Servo wiring](https://learn.adafruit.com/using-servos-with-circuitpython/hardware)

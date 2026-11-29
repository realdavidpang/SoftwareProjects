# Servo-driven desk status flag

Flip a physical sign between Available and In a meeting.

**Time and effort** · 2-4 hours · Moderate

**Prerequisites** · Use a multimeter and identify the servo's power, ground, and signal leads.

**Shared bench kit** · Original Raspberry Pi Pico (RP2040) with headers, USB data cable, breadboard, jumper wires, multimeter, and a computer with a serial terminal.

**Project parts** · 5 V positional micro servo accepting 3.3 V control; regulated 5 V supply rated for servo stall current; button; cardboard, tape and servo horn.

## What you’ll learn

Servo PWM, external 5 V, pushbutton, linkage travel.

1. Try two positions with the servo unloaded.
2. Confirm each button press toggles once.
3. Attach the flag and check clearance at both ends of travel.

## Wiring

Pin names are GPIO labels on the original Pico. Disconnect power before changing wiring.

| Connection | Wiring |
|---|---|
| Servo signal | GP15 to servo signal |
| Servo power | External regulated 5 V to servo +; supply GND joins servo GND and Pico GND |
| Button | GP2 to GND when pressed |

## Setup

1. Flash the [CircuitPython UF2](https://circuitpython.org/board/raspberry_pi_pico/) using BOOTSEL, then open the CIRCUITPY drive. See the [bench setup](../../README.md) for help.
2. The firmware uses only built-in CircuitPython modules.
3. After checking wiring, copy `code.py` to the CIRCUITPY root. Open the [USB serial console](https://learn.adafruit.com/welcome-to-circuitpython/kattni-connecting-to-the-serial-console) for logs and calibration. To replay startup output, press Ctrl+C, then Ctrl+D at the prompt.

## Build

1. Bench-test the unmounted servo. Connect supply ground to Pico ground while keeping the external positive rail separate from Pico power.
2. Run the starter and toggle positions with the button. Adjust the two pulse widths conservatively if the servo buzzes or binds.
3. With the horn centered near the first position, switch off the servo supply and attach a lightweight cardboard flag to the horn.
4. Power up and check clearance through the full sweep. Secure the servo and add an enclosure only after testing both positions.

## Bench test

Toggle ten times. The flag should reach both readable positions without stalling or resetting the Pico.

## Next experiment

Make a hinged flag and compare how moving the linkage attachment changes the travel.

## Reference

[Servo wiring](https://learn.adafruit.com/using-servos-with-circuitpython/hardware)

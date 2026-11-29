# USB mute button

Put a physical meeting-app mute shortcut on your desk.

**Time and effort** · 1-2 hours · Easy

**Prerequisites** · Know how to edit a Python constant and locate a keyboard shortcut.

**Shared bench kit** · Original Raspberry Pi Pico (RP2040) with headers, USB data cable, breadboard, jumper wires, multimeter, and a computer with a serial terminal.

**Project parts** · Momentary pushbutton; small box or mounting plate; USB data cable.

## What you’ll learn

USB HID, keyboard shortcuts, button debouncing.

1. Send one letter to a disposable note.
2. Hold the button and make sure the letter appears once.
3. Set the meeting shortcut and verify the app's mute indicator.

## Wiring

Pin names are GPIO labels on the original Pico. Disconnect power before changing wiring.

| Connection | Wiring |
|---|---|
| Button | GP2 to GND when pressed |
| Status LED | Onboard LED gives one flash per transmitted shortcut |

## Setup

1. Flash the [CircuitPython UF2](https://circuitpython.org/board/raspberry_pi_pico/) using BOOTSEL, then open the CIRCUITPY drive. See the [bench setup](../../README.md) for help.
2. With the Pico connected, run `circup install adafruit_hid` on your computer. With a manual install, copy those same modules from the matching Adafruit bundle into `CIRCUITPY/lib`.
3. After checking wiring, copy `code.py` to the CIRCUITPY root. Open the [USB serial console](https://learn.adafruit.com/welcome-to-circuitpython/kattni-connecting-to-the-serial-console) for logs and calibration. To replay startup output, press Ctrl+C, then Ctrl+D at the prompt.

## Build

1. Find and manually test your meeting app's shortcut. Determine whether it works in the background or needs app focus.
2. Wire the button, install the HID library, and copy the starter with its default single-letter shortcut.
3. Open a disposable note. Confirm a held press sends exactly one character.
4. Set SHORTCUT to the meeting shortcut and test in a private call. Check the app's own mute indicator.

## Bench test

Test again after unplugging and reconnecting the Pico. Confirm a normal press works after boot and a held button causes no repeats.

## Next experiment

Add a second button for push-to-talk or another shortcut your app supports.

## Reference

[USB HID](https://docs.circuitpython.org/projects/hid/en/latest/)

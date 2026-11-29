# USB mute button

Put a physical meeting-app mute shortcut on your desk.

**Time and effort** · 1-2 hours · Easy

**Prerequisites** · Know how to edit a Python constant and locate a keyboard shortcut.

**Shared bench kit** · Original Raspberry Pi Pico (RP2040) with headers, USB data cable, breadboard, jumper wires, multimeter, and a computer with a serial terminal.

**Project parts** · Momentary pushbutton; small box or mounting plate; USB data cable.

## What you’ll learn

USB HID, keyboard shortcuts, button debouncing.

- Send one letter to a disposable note. [Example](images/step-03.png)
- Hold the button and make sure the letter appears once. [Example](images/step-03.png)
- Set the meeting shortcut and verify the app's mute indicator. [Example](images/step-04.png)

## Wiring

Pin names are GPIO labels on the original Pico. Disconnect power before changing wiring.

| Connection | Wiring |
|---|---|
| Button | GP2 to GND when pressed |
| Status LED | Onboard LED gives one flash per transmitted shortcut |

## Setup

1. Flash the [CircuitPython UF2](https://circuitpython.org/board/raspberry_pi_pico/) using BOOTSEL, then open the CIRCUITPY drive. See the [bench setup](../../README.md) for help.

   ![Flash CircuitPython on the original Pico. Hold BOOTSEL: Plug in the USB data cable. RPI-RP2: Copy the Pico UF2. CIRCUITPY: Wait for it to remount](../../images/board/step-01.png)

2. With the Pico connected, run `circup install adafruit_hid` on your computer. With a manual install, copy those same modules from the matching Adafruit bundle into `CIRCUITPY/lib`.

   ![Install the project libraries. Project README: Find the library list. CIRCUITPY drive: Open or create lib. Matching bundle: Copy the required modules](../../images/board/step-02.png)

3. After checking wiring, copy `code.py` to the CIRCUITPY root. Open the [USB serial console](https://learn.adafruit.com/welcome-to-circuitpython/kattni-connecting-to-the-serial-console) for logs and calibration. To replay startup output, press Ctrl+C, then Ctrl+D at the prompt.

   ![Copy the starter and check serial output. After wiring: Reconnect the Pico. CIRCUITPY root: Copy code.py. USB serial: Ctrl+C then Ctrl+D restarts](../../images/project-setup/step-02.png)

## Build

1. Find and manually test your meeting app's shortcut. Determine whether it works in the background or needs app focus.

   ![Confirm the shortcut in your app. App focused: Press its mute shortcut. Mute indicator: Check the app changed state. App unfocused: Test if the shortcut still works](images/step-01.png)

2. Wire the button, install the HID library, and copy the starter with its default single-letter shortcut.

   ![Connect the button and install HID support. Pico GP2 to Momentary button to GND. CIRCUITPY/lib to adafruit_hid. CIRCUITPY root to code.py](images/step-02.png)

3. Open a disposable note. Confirm a held press sends exactly one character.

   ![Hold the test button in a disposable note. m](images/step-03.png)

4. Set SHORTCUT to the meeting shortcut and test in a private call. Check the app's own mute indicator.

   ![Test in a private call. SHORTCUT: Set your app keys. Press once: Pico sends the shortcut. App indicator: Verify the mute state](images/step-04.png)

## Bench test

Test again after unplugging and reconnecting the Pico. Confirm a normal press works after boot and a held button causes no repeats.

![Verify after reconnecting USB. Reconnect the Pico: Wait for the board to start. Tap the button: One shortcut fires. Hold the button: No repeated shortcuts](images/step-05.png)

## Next experiment

Add a second button for push-to-talk or another shortcut your app supports.

## Reference

[USB HID](https://docs.circuitpython.org/projects/hid/en/latest/)

# USB mute button | Original Raspberry Pi Pico with CircuitPython
# Wire the circuit using README.md before copying this file to CIRCUITPY.

import time

import board
import digitalio
import keypad
import usb_hid
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keycode import Keycode

def output(pin):
    """Start a digital output in the low state."""
    line = digitalio.DigitalInOut(pin)
    line.switch_to_output(value=False)
    return line

# Default is a harmless single letter for testing in a disposable note.
# Replace it with the tuple for the shortcut you confirmed in your app.
SHORTCUT = (Keycode.M,)
led = output(board.LED)
keyboard = Keyboard(usb_hid.devices)

# Read the initial level before handing the pin to the debounced scanner.
with digitalio.DigitalInOut(board.GP2) as initial:
    initial.switch_to_input(pull=digitalio.Pull.UP)
    armed = initial.value

button = keypad.Keys((board.GP2,), value_when_pressed=False, debounce_threshold=2)
led_until = 0
while True:
    event = button.events.get()
    if event is not None:
        if event.released:
            armed = True
        elif event.pressed and armed:
            try:
                keyboard.send(*SHORTCUT)
                led_until = time.monotonic() + 0.10
            except OSError:
                print("Connect to a USB host and try again.")
    led.value = time.monotonic() < led_until
    time.sleep(0.01)

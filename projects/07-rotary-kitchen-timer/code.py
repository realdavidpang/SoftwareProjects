# Rotary-dial kitchen timer | Original Raspberry Pi Pico with CircuitPython
# Wire the circuit using README.md before copying this file to CIRCUITPY.

import math
import time

import adafruit_ssd1306
import board
import busio
import keypad
import pwmio
import rotaryio

# The Pico scans this button in the background while a display or sensor updates.
button = keypad.Keys((board.GP2,), value_when_pressed=False, debounce_threshold=2)

def pressed():
    """Consume queued transitions and report one new press."""
    event = button.events.get()
    while event is not None:
        if event.pressed:
            return True
        event = button.events.get()
    return False

def write_display(first, second):
    display.fill(0)
    display.text(first, 0, 4, 1)
    display.text(second, 0, 20, 1)
    display.show()

ENCODER_DIVISOR = 4
SECONDS_PER_CLICK = 5
encoder = rotaryio.IncrementalEncoder(board.GP8, board.GP9, divisor=ENCODER_DIVISOR)
display = adafruit_ssd1306.SSD1306_I2C(
    128, 32, busio.I2C(board.GP5, board.GP4), addr=0x3C
)
tone = pwmio.PWMOut(board.GP14, frequency=2500, duty_cycle=0)
previous_position = encoder.position
set_seconds = 30
deadline = 0
state = "SET"
last_view = None

while True:
    now = time.monotonic()
    position = encoder.position
    if state == "SET":
        set_seconds = max(5, min(3600, set_seconds +
                                 (position - previous_position) * SECONDS_PER_CLICK))
    previous_position = position

    if pressed():
        if state == "SET":
            deadline = now + set_seconds
            state = "RUN"
        else:
            state = "SET"

    seconds = set_seconds
    if state == "RUN":
        seconds = max(0, math.ceil(deadline - now))
        if seconds == 0:
            state = "DONE"
    elif state == "DONE":
        seconds = 0

    tone.duty_cycle = 32768 if state == "DONE" else 0
    view = (state, seconds)
    if view != last_view:
        write_display(state, "{:02d}:{:02d}".format(seconds // 60, seconds % 60))
        last_view = view
    time.sleep(0.02)

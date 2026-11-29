# Timed parts dispenser | Original Raspberry Pi Pico with CircuitPython
# Wire the circuit using README.md before copying this file to CIRCUITPY.

import time

import board
import keypad
import pwmio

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

def move(pulse_us):
    # Standard positional servos repeat one pulse every 20 ms (50 Hz).
    servo.duty_cycle = round(pulse_us * 65535 / 20000)

CLOSED_US = 1300
OPEN_US = 1700
OPEN_S = 0.35
INTERVAL_S = 5.0  # Set longer than OPEN_S plus mechanical return time.
servo = pwmio.PWMOut(board.GP15, frequency=50, duty_cycle=0)
move(CLOSED_US)
enabled = False
gate_open = False
next_drop = 0
close_at = 0

while True:
    now = time.monotonic()
    if pressed():
        enabled = not enabled
        gate_open = False
        move(CLOSED_US)
        next_drop = now
    if gate_open and now >= close_at:
        move(CLOSED_US)
        gate_open = False
    elif enabled and not gate_open and now >= next_drop:
        move(OPEN_US)
        gate_open = True
        close_at = now + OPEN_S
        next_drop = now + INTERVAL_S
    time.sleep(0.01)

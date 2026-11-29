# Servo-driven desk status flag | Original Raspberry Pi Pico with CircuitPython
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

# Tune unloaded before fitting the flag. Keep travel conservative.
AVAILABLE_US = 1300
BUSY_US = 1700
servo = pwmio.PWMOut(board.GP15, frequency=50, duty_cycle=0)
busy = False
move(AVAILABLE_US)

while True:
    if pressed():
        busy = not busy
        move(BUSY_US if busy else AVAILABLE_US)
        print("Busy" if busy else "Available")
    time.sleep(0.01)

# Motorized camera turntable | Original Raspberry Pi Pico with CircuitPython
# Wire the circuit using README.md before copying this file to CIRCUITPY.

import time

import board
import digitalio
import keypad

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

def output(pin):
    """Start a digital output in the low state."""
    line = digitalio.DigitalInOut(pin)
    line.switch_to_output(value=False)
    return line

STEPS_PER_REV = 4076  # Approximate half-steps for this geared motor; calibrate.
STATIONS = 12
STEP_S = 0.003
PHASES = (
    (1, 0, 0, 0), (1, 1, 0, 0), (0, 1, 0, 0), (0, 1, 1, 0),
    (0, 0, 1, 0), (0, 0, 1, 1), (0, 0, 0, 1), (1, 0, 0, 1),
)
driver_inputs = [output(pin) for pin in (board.GP10, board.GP11, board.GP12, board.GP13)]
position = 0
station = 0

while True:
    if pressed():
        # Accumulate rounding across stations so a revolution uses all steps.
        station += 1
        target = round(station * STEPS_PER_REV / STATIONS)
        try:
            while position < target:
                phase = PHASES[position % len(PHASES)]
                for line, level in zip(driver_inputs, phase):
                    line.value = bool(level)
                position += 1
                time.sleep(STEP_S)
        finally:
            for line in driver_inputs:
                line.value = False  # Remove coil power while taking photos.
            button.events.clear()  # Ignore button activity during travel.
        print("Station:", (station - 1) % STATIONS + 1)
    time.sleep(0.01)

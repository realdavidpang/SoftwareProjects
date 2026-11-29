# Door-left-open reminder | Original Raspberry Pi Pico with CircuitPython
# Wire the circuit using README.md before copying this file to CIRCUITPY.

import time

import board
import digitalio
import pwmio

def pullup(pin):
    """An open switch reads True, a switch to GND reads False."""
    line = digitalio.DigitalInOut(pin)
    line.switch_to_input(pull=digitalio.Pull.UP)
    return line

def output(pin):
    """Start a digital output in the low state."""
    line = digitalio.DigitalInOut(pin)
    line.switch_to_output(value=False)
    return line

ALARM_DELAY = 30.0  # Use 3.0 for quick testing, then restore 30.0.
DEBOUNCE_S = 0.04
door = pullup(board.GP2)
led = output(board.GP15)
tone = pwmio.PWMOut(board.GP14, frequency=2500, duty_cycle=0)

raw_open = stable_open = door.value
changed_at = time.monotonic()
opened_at = changed_at

while True:
    now = time.monotonic()
    reading = door.value
    if reading != raw_open:
        raw_open = reading
        changed_at = now
    if raw_open != stable_open and now - changed_at >= DEBOUNCE_S:
        stable_open = raw_open
        opened_at = now

    led.value = stable_open
    alarming = stable_open and now - opened_at >= ALARM_DELAY
    tone.duty_cycle = 32768 if alarming else 0
    time.sleep(0.01)

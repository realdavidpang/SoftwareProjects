# Workbench parts counter | Original Raspberry Pi Pico with CircuitPython
# Wire the circuit using README.md before copying this file to CIRCUITPY.

import time

import board
import digitalio

def pullup(pin):
    """An open switch reads True, a switch to GND reads False."""
    line = digitalio.DigitalInOut(pin)
    line.switch_to_input(pull=digitalio.Pull.UP)
    return line

MIN_BLOCK_S = 0.004
REARM_S = 0.025
receiver = pullup(board.GP2)
count = 0
armed = False
edge_at = time.monotonic()
blocked = receiver.value

print("Count: 0")
while True:
    now = time.monotonic()
    reading = receiver.value  # Open collector: high when the beam is blocked.
    if reading != blocked:
        edge_at = now
        blocked = reading

    duration = now - edge_at
    if blocked and armed and duration >= MIN_BLOCK_S:
        count += 1
        armed = False
        print("Count:", count)
    elif not blocked and duration >= REARM_S:
        armed = True
    time.sleep(0.001)

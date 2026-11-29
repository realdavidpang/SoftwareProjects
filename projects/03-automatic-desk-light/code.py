# Automatic desk light | Original Raspberry Pi Pico with CircuitPython
# Wire the circuit using README.md before copying this file to CIRCUITPY.

import time

import analogio
import board
import pwmio

DARK_RAW = 7000
BRIGHT_RAW = 45000
SMOOTHING = 0.12
sensor = analogio.AnalogIn(board.GP26)
lamp = pwmio.PWMOut(board.GP15, frequency=1000, duty_cycle=0)

if BRIGHT_RAW <= DARK_RAW:
    raise ValueError("BRIGHT_RAW must exceed DARK_RAW")

filtered = sensor.value
next_log = 0
while True:
    raw = sensor.value
    filtered += SMOOTHING * (raw - filtered)
    # The divider voltage rises in bright light, so invert the mapped value.
    darkness = (BRIGHT_RAW - filtered) / (BRIGHT_RAW - DARK_RAW)
    lamp.duty_cycle = round(65535 * max(0, min(1, darkness)))
    now = time.monotonic()
    if now >= next_log:
        print("raw:", raw, "duty:", lamp.duty_cycle)
        next_log = now + 0.5
    time.sleep(0.02)

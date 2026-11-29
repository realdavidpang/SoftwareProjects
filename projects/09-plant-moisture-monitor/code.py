# Plant moisture monitor | Original Raspberry Pi Pico with CircuitPython
# Wire the circuit using README.md before copying this file to CIRCUITPY.

import time

import analogio
import board
import digitalio

def output(pin):
    """Start a digital output in the low state."""
    line = digitalio.DigitalInOut(pin)
    line.switch_to_output(value=False)
    return line

# Replace both with measurements taken in the same pot, at the same depth.
DRY_RAW = 45000
WET_RAW = 25000
ALERT_PCT = 25
CLEAR_PCT = 30
sensor = analogio.AnalogIn(board.GP26)
led = output(board.GP15)

if DRY_RAW == WET_RAW:
    raise ValueError("Calibrate with two distinct readings")

dry_alert = False
while True:
    raw = sum(sensor.value for _ in range(8)) / 8
    # Works for sensors that read either higher or lower when wet.
    relative = 100 * (raw - DRY_RAW) / (WET_RAW - DRY_RAW)
    relative = max(0, min(100, relative))
    threshold = CLEAR_PCT if dry_alert else ALERT_PCT
    dry_alert = relative < threshold
    led.value = dry_alert
    print("raw: {:.0f}, relative moisture: {:.0f}%".format(raw, relative))
    time.sleep(1)

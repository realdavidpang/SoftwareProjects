# Bottle-fill indicator | Original Raspberry Pi Pico with CircuitPython
# Wire the circuit using README.md before copying this file to CIRCUITPY.

import board
import digitalio
import keypad
from adafruit_hx711.analog_in import AnalogIn
from adafruit_hx711.hx711 import HX711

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

def scale_input():
    data = digitalio.DigitalInOut(board.GP6)
    data.switch_to_input()
    clock = digitalio.DigitalInOut(board.GP7)
    clock.switch_to_output(value=False)
    converter = HX711(data, clock)
    return AnalogIn(converter, HX711.CHAN_A_GAIN_128)


def mean_counts(samples=6):
    """Keep integer precision for the HX711 raw counts."""
    return sum(channel.value for _ in range(samples)) // samples

COUNTS_PER_GRAM = 0.0  # Signed raw delta divided by calibration mass in grams.
TARGET_G = 250.0
CLEAR_MARGIN_G = 3.0
channel = scale_input()
led = output(board.GP15)
offset = mean_counts(12)
reached = False

while True:
    if pressed():
        offset = mean_counts(12)
        reached = False
    delta = mean_counts() - offset
    if not COUNTS_PER_GRAM:
        print("Calibration mode, raw delta:", delta)
        continue

    grams = delta / COUNTS_PER_GRAM
    # Hysteresis keeps the LED steady when the reading hovers near the target.
    threshold = TARGET_G - CLEAR_MARGIN_G if reached else TARGET_G
    reached = grams >= threshold
    led.value = reached
    print("{:.1f} g (target {:.1f} g)".format(grams, TARGET_G))

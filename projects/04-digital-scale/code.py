# Digital coffee or parts scale | Original Raspberry Pi Pico with CircuitPython
# Wire the circuit using README.md before copying this file to CIRCUITPY.

import board
import busio
import digitalio
import keypad

import adafruit_ssd1306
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

def write_display(first, second):
    display.fill(0)
    display.text(first, 0, 4, 1)
    display.text(second, 0, 20, 1)
    display.show()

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

# Set this to signed raw delta / known grams. Zero leaves calibration mode on.
COUNTS_PER_GRAM = 0.0
display = adafruit_ssd1306.SSD1306_I2C(
    128, 32, busio.I2C(board.GP5, board.GP4), addr=0x3C
)
channel = scale_input()
offset = mean_counts(12)

while True:
    if pressed():
        offset = mean_counts(12)
    delta = mean_counts() - offset
    print("raw delta:", delta)
    if COUNTS_PER_GRAM:
        grams = delta / COUNTS_PER_GRAM
        write_display("Coffee / parts", "{:.1f} g".format(grams))
    else:
        write_display("Calibrate first", "raw: {}".format(delta))

# Digital angle gauge | Original Raspberry Pi Pico with CircuitPython
# Wire the circuit using README.md before copying this file to CIRCUITPY.

import math
import time

import adafruit_lis3dh
import adafruit_ssd1306
import board
import busio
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

def write_display(first, second):
    display.fill(0)
    display.text(first, 0, 4, 1)
    display.text(second, 0, 20, 1)
    display.show()

i2c = busio.I2C(board.GP5, board.GP4)
sensor = adafruit_lis3dh.LIS3DH_I2C(i2c, address=0x18)
display = adafruit_ssd1306.SSD1306_I2C(128, 32, i2c, addr=0x3C)
zero_deg = 0.0

def read_angle():
    # Average X and Z while the fixture is still. Keep the other tilt axis flat.
    sum_x = 0.0
    sum_z = 0.0
    for _ in range(12):
        x, _, z = sensor.acceleration
        sum_x += x
        sum_z += z
        time.sleep(0.01)
    return math.degrees(math.atan2(sum_x, sum_z))

while True:
    angle = read_angle()
    if pressed():
        zero_deg = angle
    relative = (angle - zero_deg + 180) % 360 - 180
    write_display("Relative tilt", "{:+.1f} deg".format(relative))
    time.sleep(0.08)

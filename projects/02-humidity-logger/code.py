# Humidity logger | Original Raspberry Pi Pico with CircuitPython
# Wire the circuit using README.md before copying this file to CIRCUITPY.

import time

import adafruit_sht31d
import board
import busio

INTERVAL_S = 10
sensor = adafruit_sht31d.SHT31D(busio.I2C(board.GP5, board.GP4))

# Capture USB serial to a host file. Elapsed seconds reset at board restart.
start = time.monotonic()
print("elapsed_s,temperature_c,humidity_pct")
while True:
    try:
        print("{:.1f},{:.2f},{:.2f}".format(
            time.monotonic() - start, sensor.temperature, sensor.relative_humidity
        ))
    except (OSError, RuntimeError) as error:
        # Keep a bad sample from stopping a long capture.
        print("# sensor read failed:", error)
    time.sleep(INTERVAL_S)

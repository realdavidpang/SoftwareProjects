# USB-powered fan controller | Original Raspberry Pi Pico with CircuitPython
# Wire the circuit using README.md before copying this file to CIRCUITPY.

import time

import analogio
import board
import pwmio

COOL_C = 24.0
WARM_C = 34.0
MIN_FAN = 0.30  # Adjust upward if your particular fan won't spin reliably.
sensor = analogio.AnalogIn(board.GP26)
pwm = pwmio.PWMOut(board.GP15, frequency=25000, duty_cycle=0)

if WARM_C <= COOL_C:
    raise ValueError("WARM_C must exceed COOL_C")

temperature = None
while True:
    volts = (sum(sensor.value for _ in range(16)) / 16) * 3.3 / 65535
    # TMP36 has a 0.5 V offset and a slope of 10 mV per degree C.
    measured = (volts - 0.5) * 100
    temperature = measured if temperature is None else (
        temperature + 0.2 * (measured - temperature)
    )
    ratio = (temperature - COOL_C) / (WARM_C - COOL_C)
    duty = MIN_FAN + (1 - MIN_FAN) * max(0, min(1, ratio))
    # The transistor pulls the fan's control line low when the Pico is high.
    pwm.duty_cycle = round(65535 * (1 - duty))
    print("{:.1f} C, fan command {:.0f}%".format(temperature, 100 * duty))
    time.sleep(0.2)

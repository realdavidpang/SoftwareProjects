# AA / AAA battery tester | Original Raspberry Pi Pico with CircuitPython
# Wire the circuit using README.md before copying this file to CIRCUITPY.

import time

import analogio
import board

# For better agreement, set ADC_REF_V from the Pico's measured 3V3 rail.
# The load is controlled by the physical momentary switch, not the Pico.
ADC_REF_V = 3.3
sense = analogio.AnalogIn(board.GP26)

while True:
    raw = sum(sense.value for _ in range(16)) / 16
    volts = raw * ADC_REF_V / 65535
    print("{:.3f} V".format(volts))
    time.sleep(0.2)

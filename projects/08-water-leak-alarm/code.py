# Water leak alarm | Original Raspberry Pi Pico with CircuitPython
# Wire the circuit using README.md before copying this file to CIRCUITPY.

import time

import analogio
import board
import digitalio
import pwmio

def output(pin):
    """Start a digital output in the low state."""
    line = digitalio.DigitalInOut(pin)
    line.switch_to_output(value=False)
    return line

WET_RAW = 18000  # Choose between the readings for dry and wet probes.
probe_power = output(board.GP10)
probe_sense = analogio.AnalogIn(board.GP26)
tone = pwmio.PWMOut(board.GP14, frequency=2500, duty_cycle=0)
wet_samples = 0

while True:
    # Brief excitation reduces the time current flows through wet probes.
    probe_power.value = True
    try:
        time.sleep(0.025)
        raw = probe_sense.value
    finally:
        probe_power.value = False
    wet_samples = min(3, wet_samples + 1) if raw >= WET_RAW else 0
    tone.duty_cycle = 32768 if wet_samples >= 3 else 0
    print("raw:", raw, "wet samples:", wet_samples)
    time.sleep(0.5)

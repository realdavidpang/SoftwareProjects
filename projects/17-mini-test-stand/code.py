# Mini test stand | Original Raspberry Pi Pico with CircuitPython
# Wire the circuit using README.md before copying this file to CIRCUITPY.

import time

import board
import digitalio
import keypad
import pwmio

def pullup(pin):
    """An open switch reads True, a switch to GND reads False."""
    line = digitalio.DigitalInOut(pin)
    line.switch_to_input(pull=digitalio.Pull.UP)
    return line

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

def move(pulse_us):
    # Standard positional servos repeat one pulse every 20 ms (50 Hz).
    servo.duty_cycle = round(pulse_us * 65535 / 20000)

REST_US = 1300
TEST_US = 1650
MOVE_S = 0.8
MAX_CYCLES = 10
servo = pwmio.PWMOut(board.GP15, frequency=50, duty_cycle=0)
feedback = pullup(board.GP3)
move(REST_US)
state = "IDLE"
start = deadline = time.monotonic()
completed = 0

def report(result):
    print("{:.2f},{},{}".format(time.monotonic() - start, completed, result))

print("elapsed_s,verified_cycles,result")
while True:
    now = time.monotonic()
    changed_by_button = pressed()
    if changed_by_button:
        if state != "IDLE":
            move(REST_US)
            state = "IDLE"
            deadline = now + MOVE_S
            report("stopped")
        elif now >= deadline:
            start = now
            completed = 0
            if feedback.value:
                move(TEST_US)
                state = "PRESS"
                deadline = now + MOVE_S
            else:
                report("fault_switch_closed_at_rest")
    elif state == "PRESS" and now >= deadline:
        move(REST_US)
        if feedback.value:
            state = "IDLE"
            deadline = now + MOVE_S
            report("fault_switch_did_not_close")
        else:
            state = "RELEASE"
            deadline = now + MOVE_S
    elif state == "RELEASE" and now >= deadline:
        if not feedback.value:
            state = "IDLE"
            report("fault_switch_did_not_open")
        else:
            completed += 1
            report("ok")
            if completed >= MAX_CYCLES:
                state = "IDLE"
                report("complete")
            else:
                move(TEST_US)
                state = "PRESS"
                deadline = now + MOVE_S
    time.sleep(0.01)

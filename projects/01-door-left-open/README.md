# Door-left-open reminder

Use a cabinet, closet, or workshop door that is often left open.

**Time and effort** · 1-2 hours · Easy

**Prerequisites** · Read a breadboard rail and identify an LED's polarity.

**Shared bench kit** · Original Raspberry Pi Pico (RP2040) with headers, USB data cable, breadboard, jumper wires, multimeter, and a computer with a serial terminal.

**Project parts** · Normally-open magnetic reed switch with matching magnet; red LED; 330 ohm resistor; passive piezo disc; 220 ohm resistor; mounting tape.

## What you’ll learn

Reed switch, GPIO pull-up, debouncing, PWM tone.

1. Move the magnet and confirm the switch changes state.
2. Get the LED to follow the door before adding sound.
3. Try a 3-second alarm and close the door to silence it.

[Arduino Uno R3 variant and sketch](arduino/README.md)

## Wiring

Pin names are GPIO labels on the original Pico. Disconnect power before changing wiring.

| Connection | Wiring |
|---|---|
| Reed switch | GP2 and GND; magnet closes switch when door is shut |
| Red LED | GP15 through 330 ohm to anode; cathode to GND |
| Passive piezo disc | GP14 through 220 ohm to +; other lead to GND |

## Setup

1. Flash the [CircuitPython UF2](https://circuitpython.org/board/raspberry_pi_pico/) using BOOTSEL, then open the CIRCUITPY drive. See the [bench setup](../../README.md) for help.
2. The firmware uses only built-in CircuitPython modules.
3. After checking wiring, copy `code.py` to the CIRCUITPY root. Open the [USB serial console](https://learn.adafruit.com/welcome-to-circuitpython/kattni-connecting-to-the-serial-console) for logs and calibration. To replay startup output, press Ctrl+C, then Ctrl+D at the prompt.

## Build

1. Power off and wire the switch first. Hold the magnet close and use a multimeter in continuity mode to find the reliable activation distance.
2. Add the LED and piezo. Run the firmware with ALARM_DELAY set to 3 seconds during bring-up.
3. Move the magnet away. The LED should light immediately and the tone should start after the delay. Bring the magnet back to clear both.
4. Tape the switch to the frame and the magnet to the door. Adjust alignment so the circuit stays closed even if the door wiggles.
5. Restore the 30-second delay and secure the wires away from the hinge.

## Bench test

Test ten open-close cycles. A short opening should never sound the piezo, and closing during an alarm should silence it.

## Next experiment

Try a few different mounting gaps and measure the largest one that works consistently.

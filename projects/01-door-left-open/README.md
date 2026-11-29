# Door-left-open reminder

Use a cabinet, closet, or workshop door that is often left open.

**Time and effort** · 1-2 hours · Easy

**Prerequisites** · Read a breadboard rail and identify an LED's polarity.

**Shared bench kit** · Original Raspberry Pi Pico (RP2040) with headers, USB data cable, breadboard, jumper wires, multimeter, and a computer with a serial terminal.

**Project parts** · Normally-open magnetic reed switch with matching magnet; red LED; 330 ohm resistor; passive piezo disc; 220 ohm resistor; mounting tape.

## What you’ll learn

Reed switch, GPIO pull-up, debouncing, PWM tone.

- Move the magnet and confirm the switch changes state. [Example](images/step-01.png)
- Get the LED to follow the door before adding sound. [Example](images/step-02.png)
- Try a 3-second alarm and close the door to silence it. [Example](images/step-03.png)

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

   ![Flash CircuitPython on the original Pico. Hold BOOTSEL: Plug in the USB data cable. RPI-RP2: Copy the Pico UF2. CIRCUITPY: Wait for it to remount](../../images/board/step-01.png)

2. The firmware uses only built-in CircuitPython modules.

   ![This project uses built-in modules. CircuitPython installed: The modules are already on the board. CIRCUITPY root: Copy the project code.py. Ready to run: No library download needed](../../images/project-setup/step-01.png)

3. After checking wiring, copy `code.py` to the CIRCUITPY root. Open the [USB serial console](https://learn.adafruit.com/welcome-to-circuitpython/kattni-connecting-to-the-serial-console) for logs and calibration. To replay startup output, press Ctrl+C, then Ctrl+D at the prompt.

   ![Copy the starter and check serial output. After wiring: Reconnect the Pico. CIRCUITPY root: Copy code.py. USB serial: Ctrl+C then Ctrl+D restarts](../../images/project-setup/step-02.png)

## Build

1. Power off and wire the switch first. Hold the magnet close and use a multimeter in continuity mode to find the reliable activation distance.

   ![Check the reed switch with power off. Magnet nearby: Reed contacts close. Continuity mode: The meter beeps. Magnet moved away: No continuity](images/step-01.png)

2. Add the LED and piezo. Run the firmware with ALARM_DELAY set to 3 seconds during bring-up.

   ![Add the two outputs. GP15 to 330 ohms to LED (anode to cathode) to GND. GP14 to 220 ohms to Passive piezo (+ to −) to GND. ALARM_DELAY to 3.0 seconds](images/step-02.png)

3. Move the magnet away. The LED should light immediately and the tone should start after the delay. Bring the magnet back to clear both.

   ![Verify the order of events. Door opens: LED turns on. 3 seconds pass: Piezo starts. Door shuts: LED and piezo stop](images/step-03.png)

4. Tape the switch to the frame and the magnet to the door. Adjust alignment so the circuit stays closed even if the door wiggles.

   ![Align the magnet and reed switch. Reed switch on the frame. Magnet on the door. Check the gap with the door shut](images/step-04.png)

5. Restore the 30-second delay and secure the wires away from the hinge.

   ![Set the final delay and route the leads. ALARM_DELAY: 30.0 seconds. Hinge area: Keep wires out of the sweep. Final placement: Door closes freely](images/step-05.png)

## Bench test

Test ten open-close cycles. A short opening should never sound the piezo, and closing during an alarm should silence it.

![Bench test the alarm. Brief opening: LED only. Open past 30 s: Tone sounds. Close during tone: Tone stops promptly](images/step-06.png)

## Next experiment

Try a few different mounting gaps and measure the largest one that works consistently.

# Water leak alarm

Get a local audible alert under a sink when moisture bridges a pair of probes.

**Time and effort** · 2-3 hours · Easy

**Prerequisites** · Identify breadboard rails and use a multimeter to check continuity.

**Shared bench kit** · Original Raspberry Pi Pico (RP2040) with headers, USB data cable, breadboard, jumper wires, multimeter, and a computer with a serial terminal.

**Project parts** · Two stainless screws or probe electrodes; 10 kilohm and 100 kilohm resistors; passive piezo disc; 220 ohm resistor; plastic tray.

## What you’ll learn

Conductivity probes, analog input, threshold, piezo.

- Record a dry value and a tap-water value. [Example](images/step-02.png)
- Set a threshold between them and trigger the tone. [Example](images/step-03.png)
- Dry the probes and verify that the tone clears. [Example](images/step-04.png)

## Wiring

Pin names are GPIO labels on the original Pico. Disconnect power before changing wiring.

| Connection | Wiring |
|---|---|
| Excitation | GP10 through 10 kilohm to probe 1 |
| Sense | Probe 2 to GP26; 100 kilohm from GP26 to GND |
| Passive piezo disc | GP14 through 220 ohm to +; other lead to GND |

## Setup

1. Flash the [CircuitPython UF2](https://circuitpython.org/board/raspberry_pi_pico/) using BOOTSEL, then open the CIRCUITPY drive. See the [bench setup](../../README.md) for help.

   ![Flash CircuitPython on the original Pico. Hold BOOTSEL: Plug in the USB data cable. RPI-RP2: Copy the Pico UF2. CIRCUITPY: Wait for it to remount](../../images/board/step-01.png)

2. The firmware uses only built-in CircuitPython modules.

   ![This project uses built-in modules. CircuitPython installed: The modules are already on the board. CIRCUITPY root: Copy the project code.py. Ready to run: No library download needed](../../images/project-setup/step-01.png)

3. After checking wiring, copy `code.py` to the CIRCUITPY root. Open the [USB serial console](https://learn.adafruit.com/welcome-to-circuitpython/kattni-connecting-to-the-serial-console) for logs and calibration. To replay startup output, press Ctrl+C, then Ctrl+D at the prompt.

   ![Copy the starter and check serial output. After wiring: Reconnect the Pico. CIRCUITPY root: Copy code.py. USB serial: Ctrl+C then Ctrl+D restarts](../../images/project-setup/step-02.png)

## Build

1. Mount two probe electrodes a few millimeters apart on a plastic support at tray level. Keep the board and USB connection above the tray.

   ![Mount both probes at the same height. Hold two stainless probes in plastic. Leave a small gap above the tray. Mount the Pico above the wet area](images/step-01.png)

2. Wire the divider and run the starter. Record the dry reading, then bridge the probes with a drop of tap water.

   ![Connect the pulsed probe divider. GP10 to 10 kΩ to Probe 1. Probe 2 to GP26 junction to 100 kΩ to GND. Dry / bridged to Compare serial readings](images/step-02.png)

3. Compare wet and dry readings and adjust WET_RAW if they are clearly separated. Retest with the kind of water you expect to detect.

   ![Pick a threshold between the readings. Dry example      120 / WET_RAW        18000 / Wet example    37000](images/step-03.png)

4. Check that three consecutive wet samples sound the piezo. Wipe the probes to dry them and make sure the alarm clears.

   ![Check that the alarm needs three wet readings. Wet sample 1: Quiet. Wet sample 2: Quiet. Wet sample 3: Alarm sounds. Wipe both probes: Alarm clears](images/step-04.png)

## Bench test

Run three wet-dry trials in the installation position. Inspect whether a puddle can reach and bridge both electrodes.

![Repeat at the installation position. Reach the probes: Puddle bridges both tips. Wait three samples: Piezo sounds. Dry and repeat: Run three trials](images/step-05.png)

## Next experiment

Change the firmware so an alarm stays latched until you press reset.

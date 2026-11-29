# Workbench parts counter

Count screws, washers, or dowels passing through a simple chute.

**Time and effort** · 3-5 hours · Moderate

**Prerequisites** · Use a digital input and build a quick cardboard fixture.

**Shared bench kit** · Original Raspberry Pi Pico (RP2040) with headers, USB data cable, breadboard, jumper wires, multimeter, and a computer with a serial terminal.

**Project parts** · 3.3 V-capable IR break-beam pair with open-collector receiver; cardboard chute; tape or brackets.

## What you’ll learn

IR break beam, open-collector input, pulse timing.

- Block and clear the beam by hand. [Example](images/step-01.png)
- Drop one part and confirm it counts once. [Example](images/step-03.png)
- Drop 20 parts and adjust alignment if the count differs. [Example](images/step-05.png)

## Wiring

Pin names are GPIO labels on the original Pico. Disconnect power before changing wiring.

| Connection | Wiring |
|---|---|
| Emitter | VCC to 3V3(OUT); GND to GND |
| Receiver | VCC to 3V3(OUT); GND to GND; output to GP2 with internal pull-up |

## Setup

1. Flash the [CircuitPython UF2](https://circuitpython.org/board/raspberry_pi_pico/) using BOOTSEL, then open the CIRCUITPY drive. See the [bench setup](../../README.md) for help.

   ![Flash CircuitPython on the original Pico. Hold BOOTSEL: Plug in the USB data cable. RPI-RP2: Copy the Pico UF2. CIRCUITPY: Wait for it to remount](../../images/board/step-01.png)

2. The firmware uses only built-in CircuitPython modules.

   ![This project uses built-in modules. CircuitPython installed: The modules are already on the board. CIRCUITPY root: Copy the project code.py. Ready to run: No library download needed](../../images/project-setup/step-01.png)

3. After checking wiring, copy `code.py` to the CIRCUITPY root. Open the [USB serial console](https://learn.adafruit.com/welcome-to-circuitpython/kattni-connecting-to-the-serial-console) for logs and calibration. To replay startup output, press Ctrl+C, then Ctrl+D at the prompt.

   ![Copy the starter and check serial output. After wiring: Reconnect the Pico. CIRCUITPY root: Copy code.py. USB serial: Ctrl+C then Ctrl+D restarts](../../images/project-setup/step-02.png)

## Build

1. Power the emitter and receiver and face them toward each other. Run the starter and interrupt the beam slowly by hand.

   ![Interrupt the beam by hand. Point emitter at receiver. Break the beam once. Confirm the count advances by one](images/step-01.png)

2. Position the pair across a cardboard chute so each falling part crosses the light path. Narrow the tip to guide one part at a time.

   ![Mount both sensors across the chute. Aim across the part path. Narrow the tip to one part. Keep the sensor mounts rigid](images/step-02.png)

3. Drop individual parts. Adjust the beam height or chute angle if a part slips past unseen or bounces back through.

   ![Find where parts bounce or slip past. Drop one part: Watch its path. Missed crossing: Move the beam into the path. Second crossing: Adjust chute angle](images/step-03.png)

4. Adjust MIN_BLOCK_S and REARM_S only after the geometry works. Give parts enough spacing for the beam to clear between them.

   ![Leave time to re-arm between parts. Example: two blocked pulses with a clear gap.](images/step-04.png)

## Bench test

Drop a known batch of 20 and compare the count. Repeat with the smallest parts you plan to count.

![Check a batch of twenty. Known batch: 20 / Count: 18 / Count: 19 / Count: 20](images/step-05.png)

## Next experiment

Try longer chutes or add a second beam to measure travel time.

## Reference

[IR break-beam pair](https://learn.adafruit.com/ir-breakbeam-sensors)

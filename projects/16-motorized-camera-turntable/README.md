# Motorized camera turntable

Index a lightweight object through repeatable angles for product photos.

**Time and effort** · 5-8 hours · Involved

**Prerequisites** · Read a motor driver pinout and assemble a centered platform.

**Shared bench kit** · Original Raspberry Pi Pico (RP2040) with headers, USB data cable, breadboard, jumper wires, multimeter, and a computer with a serial terminal.

**Project parts** · 5 V 28BYJ-48 stepper; 3.3 V-input-compatible ULN2003 driver board; regulated external 5 V supply; momentary button; lightweight platform and turntable bearing.

## What you’ll learn

28BYJ-48 stepper, ULN2003, half-stepping, bearings.

- Test one indexed move with the motor unloaded. [Example](images/step-01.png)
- Fit the platform and check a full revolution against a mark. [Example](images/step-03.png)
- Take a photo at each stop and compare the framing. [Example](images/step-04.png)

## Wiring

Pin names are GPIO labels on the original Pico. Disconnect power before changing wiring.

| Connection | Wiring |
|---|---|
| Driver inputs | IN1 to GP10; IN2 to GP11; IN3 to GP12; IN4 to GP13 |
| Motor power | Driver + to external 5 V; driver, supply and Pico grounds connected; motor plugs into driver |
| Advance button | GP2 to GND when pressed |

## Setup

1. Flash the [CircuitPython UF2](https://circuitpython.org/board/raspberry_pi_pico/) using BOOTSEL, then open the CIRCUITPY drive. See the [bench setup](../../README.md) for help.

   ![Flash CircuitPython on the original Pico. Hold BOOTSEL: Plug in the USB data cable. RPI-RP2: Copy the Pico UF2. CIRCUITPY: Wait for it to remount](../../images/board/step-01.png)

2. The firmware uses only built-in CircuitPython modules.

   ![This project uses built-in modules. CircuitPython installed: The modules are already on the board. CIRCUITPY root: Copy the project code.py. Ready to run: No library download needed](../../images/project-setup/step-01.png)

3. After checking wiring, copy `code.py` to the CIRCUITPY root. Open the [USB serial console](https://learn.adafruit.com/welcome-to-circuitpython/kattni-connecting-to-the-serial-console) for logs and calibration. To replay startup output, press Ctrl+C, then Ctrl+D at the prompt.

   ![Copy the starter and check serial output. After wiring: Reconnect the Pico. CIRCUITPY root: Copy code.py. USB serial: Ctrl+C then Ctrl+D restarts](../../images/project-setup/step-02.png)

## Build

1. Wire the driver and mark the motor shaft. With the motor unloaded, press the button once and watch the motor move one increment.

   ![Connect the driver before adding the platform. GP10 / GP11 to ULN2003 IN1 / IN2. GP12 / GP13 to ULN2003 IN3 / IN4. External +5 V to Driver +. Pico GND to Driver ground to Supply ground](images/step-01.png)

2. Add a bearing-supported platform with a centered drive coupler. Keep the object weight on the bearing so it is supported independently of the motor shaft.

   ![Support the platform on its bearing. Center the drive coupler. Bearing carries the platform weight. Keep weight off the stepper shaft](images/step-02.png)

3. Start with 12 stations. Mark your reference point, press 12 times, and adjust STEPS_PER_REV if the platform misses the original mark.

   ![Index twelve positions from a marked start. Mark the start on the rim. Press once per station. Check if twelve presses return to the mark](images/step-03.png)

4. Place a light object at the center and take one picture after each stop. Keep the camera and lighting fixed.

   ![Take a picture at each stop. Camera stays fixed: Keep framing and lighting. Advance once: Wait for motion to end. Take the next shot: Repeat at every station](images/step-04.png)

## Bench test

Repeat one full revolution. Check end alignment and compare framing of successive photos.

![Verify one full revolution. Start on the mark: Take a reference photo. 12 presses: Complete one full turn. Check the mark: Compare framing and alignment](images/step-05.png)

## Next experiment

Add a home sensor to recover the starting position after a reset.

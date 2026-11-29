# Servo-driven desk status flag

Flip a physical sign between Available and In a meeting.

**Time and effort** · 2-4 hours · Moderate

**Prerequisites** · Use a multimeter and identify the servo's power, ground, and signal leads.

**Shared bench kit** · Original Raspberry Pi Pico (RP2040) with headers, USB data cable, breadboard, jumper wires, multimeter, and a computer with a serial terminal.

**Project parts** · 5 V positional micro servo accepting 3.3 V control; regulated 5 V supply rated for servo stall current; button; cardboard, tape and servo horn.

## What you’ll learn

Servo PWM, external 5 V, pushbutton, linkage travel.

- Try two positions with the servo unloaded. [Example](images/step-02.png)
- Confirm each button press toggles once. [Example](images/step-02.png)
- Attach the flag and check clearance at both ends of travel. [Example](images/step-04.png)

## Wiring

Pin names are GPIO labels on the original Pico. Disconnect power before changing wiring.

| Connection | Wiring |
|---|---|
| Servo signal | GP15 to servo signal |
| Servo power | External regulated 5 V to servo +; supply GND joins servo GND and Pico GND |
| Button | GP2 to GND when pressed |

## Setup

1. Flash the [CircuitPython UF2](https://circuitpython.org/board/raspberry_pi_pico/) using BOOTSEL, then open the CIRCUITPY drive. See the [bench setup](../../README.md) for help.

   ![Flash CircuitPython on the original Pico. Hold BOOTSEL: Plug in the USB data cable. RPI-RP2: Copy the Pico UF2. CIRCUITPY: Wait for it to remount](../../images/board/step-01.png)

2. The firmware uses only built-in CircuitPython modules.

   ![This project uses built-in modules. CircuitPython installed: The modules are already on the board. CIRCUITPY root: Copy the project code.py. Ready to run: No library download needed](../../images/project-setup/step-01.png)

3. After checking wiring, copy `code.py` to the CIRCUITPY root. Open the [USB serial console](https://learn.adafruit.com/welcome-to-circuitpython/kattni-connecting-to-the-serial-console) for logs and calibration. To replay startup output, press Ctrl+C, then Ctrl+D at the prompt.

   ![Copy the starter and check serial output. After wiring: Reconnect the Pico. CIRCUITPY root: Copy code.py. USB serial: Ctrl+C then Ctrl+D restarts](../../images/project-setup/step-02.png)

## Build

1. Bench-test the unmounted servo. Connect supply ground to Pico ground while keeping the external positive rail separate from Pico power.

   ![Power the unloaded servo from its own supply. Pico GP15 to Servo signal. External +5 V to Servo +. Pico GND to Supply GND to Servo GND](images/step-01.png)

2. Run the starter and toggle positions with the button. Adjust the two pulse widths conservatively if the servo buzzes or binds.

   ![Choose two unloaded servo positions. AVAILABLE_US = 1300 / BUSY_US = 1700 / Button press -> Busy / Button press -> Available](images/step-02.png)

3. With the horn centered near the first position, switch off the servo supply and attach a lightweight cardboard flag to the horn.

   ![Attach the flag with servo power off. Use lightweight cardboard. Fasten the flag to the horn. Switch the external supply off first](images/step-03.png)

4. Power up and check clearance through the full sweep. Secure the servo and add an enclosure only after testing both positions.

   ![Check clearance through the full sweep. Start from Available. Watch the path between positions. Keep the enclosure outside the sweep](images/step-04.png)

## Bench test

Toggle ten times. The flag should reach both readable positions without stalling or resetting the Pico.

![Run ten toggles. First position: Available is readable. Second position: In a meeting is readable. 10 toggles: No stalls or Pico resets](images/step-05.png)

## Next experiment

Make a hinged flag and compare how moving the linkage attachment changes the travel.

## Reference

[Servo wiring](https://learn.adafruit.com/using-servos-with-circuitpython/hardware)

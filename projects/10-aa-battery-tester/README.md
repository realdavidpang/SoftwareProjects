# AA / AAA battery tester

Compare the open-circuit and loaded voltage of single alkaline cells.

**Time and effort** · 2-3 hours · Moderate

**Prerequisites** · Use Ohm's law and check voltage and polarity with a multimeter.

**Shared bench kit** · Original Raspberry Pi Pico (RP2040) with headers, USB data cable, breadboard, jumper wires, multimeter, and a computer with a serial terminal.

**Project parts** · Single-cell AA or AAA holder; 22 ohm 0.5 W resistor; normally-open momentary button; USB serial terminal.

## What you’ll learn

Analog voltage, Ohm's law, resistive load.

- Read a single cell with the load switch open. [Example](images/step-03.png)
- Press briefly and observe the voltage drop. [Example](images/step-03.png)
- Check the loaded voltage against a multimeter. [Example](images/step-05.png)

## Wiring

Pin names are GPIO labels on the original Pico. Disconnect power before changing wiring.

| Connection | Wiring |
|---|---|
| Voltage sensing | Holder + to GP26; holder - to Pico GND |
| Load branch | Holder + through momentary button and 22 ohm resistor to holder - |

## Setup

1. Flash the [CircuitPython UF2](https://circuitpython.org/board/raspberry_pi_pico/) using BOOTSEL, then open the CIRCUITPY drive. See the [bench setup](../../README.md) for help.

   ![Flash CircuitPython on the original Pico. Hold BOOTSEL: Plug in the USB data cable. RPI-RP2: Copy the Pico UF2. CIRCUITPY: Wait for it to remount](../../images/board/step-01.png)

2. The firmware uses only built-in CircuitPython modules.

   ![This project uses built-in modules. CircuitPython installed: The modules are already on the board. CIRCUITPY root: Copy the project code.py. Ready to run: No library download needed](../../images/project-setup/step-01.png)

3. After checking wiring, copy `code.py` to the CIRCUITPY root. Open the [USB serial console](https://learn.adafruit.com/welcome-to-circuitpython/kattni-connecting-to-the-serial-console) for logs and calibration. To replay startup output, press Ctrl+C, then Ctrl+D at the prompt.

   ![Copy the starter and check serial output. After wiring: Reconnect the Pico. CIRCUITPY root: Copy code.py. USB serial: Ctrl+C then Ctrl+D restarts](../../images/project-setup/step-02.png)

## Build

1. Check that the holder accepts one alkaline AA or AAA cell only. Verify holder polarity with a multimeter before attaching it.

   ![Confirm the holder and cell polarity. Use a single alkaline AA or AAA. Verify holder plus and minus. Check the polarity with a meter](images/step-01.png)

2. Wire the resistor and button in series across the cell. Check that the button is open at rest.

   ![Wire the load switch and resistor in series. Holder + to GP26. Holder − to Pico GND. Holder + to Normally-open button to 22 ohms / 0.5 W to Holder −](images/step-02.png)

3. Power the Pico via USB and run the starter. Insert a cell and read the open-circuit voltage. Briefly hold the button to read the loaded voltage, then release.

   ![Measure with the load open and closed. Pico powered: Insert the cell. Button released: Read open-circuit volts. Hold briefly: Read loaded volts](images/step-03.png)

4. Record both voltages for a fresh and an old cell. Compare how much each sags under the same load.

   ![Compare voltage sag for two cells. Cell     Open    Loaded   Sag / Fresh    1.58 V  1.48 V   0.10 V / Old      1.38 V  1.09 V   0.29 V](images/step-04.png)

## Bench test

Compare the loaded serial reading with your multimeter. Remove the cell before disconnecting Pico USB power.

![Cross-check and shut down. Multimeter: Read across the cell holder. Serial console: Compare the loaded voltage. At shutdown: Remove cell before USB power](images/step-05.png)

## Next experiment

Estimate load current using measured loaded voltage divided by 22 ohms and compare cells under identical conditions.

# AA / AAA battery tester

Compare the open-circuit and loaded voltage of single alkaline cells.

**Time and effort** · 2-3 hours · Moderate

**Prerequisites** · Use Ohm's law and check voltage and polarity with a multimeter.

**Shared bench kit** · Original Raspberry Pi Pico (RP2040) with headers, USB data cable, breadboard, jumper wires, multimeter, and a computer with a serial terminal.

**Project parts** · Single-cell AA or AAA holder; 22 ohm 0.5 W resistor; normally-open momentary button; USB serial terminal.

## What you’ll learn

Analog voltage, Ohm's law, resistive load.

1. Read a single cell with the load switch open.
2. Press briefly and observe the voltage drop.
3. Check the loaded voltage against a multimeter.

## Wiring

Pin names are GPIO labels on the original Pico. Disconnect power before changing wiring.

| Connection | Wiring |
|---|---|
| Voltage sensing | Holder + to GP26; holder - to Pico GND |
| Load branch | Holder + through momentary button and 22 ohm resistor to holder - |

## Setup

1. Flash the [CircuitPython UF2](https://circuitpython.org/board/raspberry_pi_pico/) using BOOTSEL, then open the CIRCUITPY drive. See the [bench setup](../../README.md) for help.
2. The firmware uses only built-in CircuitPython modules.
3. After checking wiring, copy `code.py` to the CIRCUITPY root. Open the [USB serial console](https://learn.adafruit.com/welcome-to-circuitpython/kattni-connecting-to-the-serial-console) for logs and calibration. To replay startup output, press Ctrl+C, then Ctrl+D at the prompt.

## Build

1. Check that the holder accepts one alkaline AA or AAA cell only. Verify holder polarity with a multimeter before attaching it.
2. Wire the resistor and button in series across the cell. Check that the button is open at rest.
3. Power the Pico via USB and run the starter. Insert a cell and read the open-circuit voltage. Briefly hold the button to read the loaded voltage, then release.
4. Record both voltages for a fresh and an old cell. Compare how much each sags under the same load.

## Bench test

Compare the loaded serial reading with your multimeter. Remove the cell before disconnecting Pico USB power.

## Next experiment

Estimate load current using measured loaded voltage divided by 22 ohms and compare cells under identical conditions.

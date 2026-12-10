# SoftwareProjects

Seventeen bench projects for the original Raspberry Pi Pico (RP2040) with CircuitPython. Each project includes a wired build, commented firmware, and a bench test.

## Start here

- [Hardware Project Handbook (PDF)](hardware-project-handbook.pdf)
- [Illustrated Build Companion (PDF)](illustrated-build-companion.pdf)
- [Software and home-server projects](software-projects.md)

Start with the door reminder for digital inputs, the desk light for analog input and PWM, or the humidity logger for I2C. Each project’s README names its technologies and gives three small milestones.

If you have an Arduino Uno R3, use either of these variants with Arduino IDE and the included C++ sketch:

- [Door-left-open reminder](projects/01-door-left-open/arduino/README.md)
- [Automatic desk light](projects/03-automatic-desk-light/arduino/README.md)

## Shared bench kit

Original Raspberry Pi Pico (RP2040) with headers, USB data cable, breadboard, jumper wires, multimeter, and a computer with a serial terminal.

## Board setup

1. Download the stable CircuitPython UF2 for the original Pico. Hold BOOTSEL while plugging in the USB data cable, then drop the UF2 onto RPI-RP2. The board remounts as CIRCUITPY.

   ![Flash CircuitPython on the original Pico. Hold BOOTSEL: Plug in the USB data cable. RPI-RP2: Copy the Pico UF2. CIRCUITPY: Wait for it to remount](images/board/step-01.png)

2. Open the project folder and install its libraries in CIRCUITPY/lib. Use the bundle matching your CircuitPython major version, or install CircUp and run the project’s listed command.

   ![Install the project libraries. Project README: Find the library list. CIRCUITPY drive: Open or create lib. Matching bundle: Copy the required modules](images/board/step-02.png)

3. Wire the hardware with power off. Reconnect USB and copy the project’s code.py to the CIRCUITPY root. It starts on save or reset.

   ![Wire before copying code.py. USB unplugged: Build the circuit. Check pin labels: Confirm grounds and voltages. CIRCUITPY root: Copy code.py after reconnecting](images/board/step-03.png)

4. Open the USB serial console. If you missed startup output, press Ctrl+C to stop and Ctrl+D at the prompt to restart. Power up external actuators only after checking wiring and clearing their travel.

   ![Open the USB serial console. Press Ctrl+C to interrupt. / >>>  / Press Ctrl+D to restart.](images/board/step-04.png)

Example readings and screen layouts are illustrative. Use the wiring tables and your component pinouts for exact connections.

## Wiring conventions

- Disconnect USB and external power before rewiring. Pico GPIO uses 3.3 V logic. Verify module power, output voltage, and polarity before plugging in.
- For servos, steppers, and the fan, use the specified external supply. Join its ground to Pico GND. Keep external +5 V separate from the Pico rails.
- For I2C use 3.3 V-compatible breakouts with pull-ups to 3.3 V. OLED examples assume address 0x3C. Confirm a module’s address if it fails to initialize.

## Project folders

- [Door-left-open reminder](projects/01-door-left-open/README.md) · 1-2 hours · Easy
- [Humidity logger](projects/02-humidity-logger/README.md) · 2-3 hours · Easy
- [Automatic desk light](projects/03-automatic-desk-light/README.md) · 2-3 hours · Easy
- [Digital coffee or parts scale](projects/04-digital-scale/README.md) · 4-6 hours · Moderate
- [Servo-driven desk status flag](projects/05-servo-status-flag/README.md) · 2-4 hours · Moderate
- [USB mute button](projects/06-usb-mute-button/README.md) · 1-2 hours · Easy
- [Rotary-dial kitchen timer](projects/07-rotary-kitchen-timer/README.md) · 3-4 hours · Moderate
- [Water leak alarm](projects/08-water-leak-alarm/README.md) · 2-3 hours · Easy
- [Plant moisture monitor](projects/09-plant-moisture-monitor/README.md) · 2-3 hours · Easy
- [AA / AAA battery tester](projects/10-aa-battery-tester/README.md) · 2-3 hours · Moderate
- [USB-powered fan controller](projects/11-usb-fan-controller/README.md) · 3-5 hours · Moderate
- [Workbench parts counter](projects/12-workbench-parts-counter/README.md) · 3-5 hours · Moderate
- [Digital angle gauge](projects/13-digital-angle-gauge/README.md) · 3-4 hours · Moderate
- [Bottle-fill indicator](projects/14-bottle-fill-indicator/README.md) · 3-5 hours · Moderate
- [Timed parts dispenser](projects/15-timed-parts-dispenser/README.md) · 3-6 hours · Moderate
- [Motorized camera turntable](projects/16-motorized-camera-turntable/README.md) · 5-8 hours · Involved
- [Mini test stand](projects/17-mini-test-stand/README.md) · 5-8 hours · Involved

## ESP32 projects

- [Ceiling vibration logger](projects/18-ceiling-vibration-logger/README.md) · Removable floor-standing mount, Arduino firmware, and Python capture and plotting

## References

- [Pico board + CircuitPython](https://circuitpython.org/board/raspberry_pi_pico/)
- [Pico pinout](https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html#pico-1-family)
- [CircuitPython library bundle](https://circuitpython.org/libraries)
- [CircUp setup](https://learn.adafruit.com/keep-your-circuitpython-libraries-on-devices-up-to-date-with-circup)
- [Serial console setup](https://learn.adafruit.com/welcome-to-circuitpython/kattni-connecting-to-the-serial-console)
- [OLED bitmap font](https://raw.githubusercontent.com/adafruit/Adafruit_CircuitPython_framebuf/main/examples/font5x8.bin)
- [SHT31-D breakout](https://learn.adafruit.com/adafruit-sht31-d-temperature-and-humidity-sensor-breakout)
- [HX711 breakout](https://learn.adafruit.com/adafruit-hx711-24-bit-adc/circuitpython)
- [Servo wiring](https://learn.adafruit.com/using-servos-with-circuitpython/hardware)
- [USB HID](https://docs.circuitpython.org/projects/hid/en/latest/)
- [Rotary encoder API](https://docs.circuitpython.org/en/latest/shared-bindings/rotaryio/)
- [PWM fan interface](https://cdn.noctua.at/media/Noctua_PWM_specifications_white_paper.pdf)
- [IR break-beam pair](https://learn.adafruit.com/ir-breakbeam-sensors)
- [LIS3DH breakout](https://learn.adafruit.com/adafruit-lis3dh-triple-axis-accelerometer-breakout/pinouts)

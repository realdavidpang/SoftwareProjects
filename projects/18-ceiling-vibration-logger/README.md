# Ceiling vibration logger

Build a removable, floor-standing mount for an ESP32 and a low-noise accelerometer. The sensor measures how much the ceiling surface moves during a thump. Use the Arduino sketch to stream three-axis acceleration and the Python script to save a CSV and generate a plot. The [Hardware Project Handbook](../../hardware-project-handbook.pdf) covers setup and capture. The [Illustrated Build Companion](../../illustrated-build-companion.pdf) shows the mount and contact test.

## Where to use it

Use the contact head for short, supervised tests on sound, smooth, fully cured painted drywall. Try it first with light pressure in an inconspicuous spot and inspect the finish afterward. Even light contact can mark fragile paint. For textured, flaking, or suspended-tile ceilings, use a sound level meter on a shelf to keep the ceiling untouched.

## Parts list

| Qty | Part | What to look for |
| --- | --- | --- |
| 1 | Tripod light stand | Wide, locking legs and a 1/4-20 male top thread or matching adapter. Measure the ceiling first. The stand plus assembled head must reach it within the stand's stated height range. |
| 1 | Stand sandbag | Ballast for the deployed legs. Use the stand manufacturer's setup instructions. |
| 2 | Flat birch plywood squares | About 100 × 100 × 9 mm each. One forms the contact plate and one bolts to the stand. |
| 3 | M4 × 55 mm flat-head screws, washers, and locknuts | Guide and retain the floating plate. Use washers that fully cover the guide holes. |
| 3 | Light compression springs | Start with roughly 25 mm free length and at least 4.5 mm inside diameter so each slides over an M4 screw. Use a matching set. |
| 1 | 1/4-20 tee nut | Fits the stand's top screw. Check the drill size on the nut packaging. |
| 1 | Piece of smooth, thin UHMW protective tape | Cover the contact face. The adhesive goes on the plate. |
| 1 | ESP32-C3-DevKitM-1 and USB data cable | The ESP32 sits just below the contact head. USB runs to the computer. |
| 1 | Analog Devices EVAL-ADXL355Z | Digital accelerometer evaluation board with four mounting holes. |
| 4 | Small flat-head machine screws, nuts, and rigid insulating spacers | Match the fastener diameter to the board holes. Use spacers tall enough to clear solder joints. |
| 1 | Short flexible wire bundle, hook-and-loop ties, and a small enclosure | Wire the sensor to the ESP32, secure the cables, and strap the ESP32 enclosure to the stand. |

Tools include a drill and bits, countersink, screwdriver, wrench, sandpaper, ruler, and soldering iron. The Manfrotto 1004BAC is one example of a stand that reaches 366 cm and has a 1/4-inch attachment. [Stand specifications](https://www.manfrotto.com/global-en/photo-master-stand-air-cushioned-1004bac/)

## Contact head

```text
                 smooth ceiling
  ==========================================
         thin protective film on plate
  +----------------------------------------+
  |          floating contact plate        |
  +----------------------------------------+
        |          [ADXL355]        |
      spring                       spring    third guide behind
        |        slack cable         |
  +----------------------------------------+
  |       fixed base with tee nut          |
  +----------------------------------------+
    washer + locknut    |   washer + locknut
                  stand top screw
                        |
                 [ESP32 enclosure]
                        |
                tripod legs + ballast
```

1. **Lay out the guide holes.** Clamp the plywood squares together. Mark three corners, about 12 mm in from both adjacent edges, and drill through both plates with a 4 mm bit. Enlarge the holes in the fixed base to 4.5–5 mm so the screws slide without binding. Countersink the contact plate so the screw heads sit below its face.
2. **Fit the sensor and stand adapter.** Use the accelerometer board as a template to mark its mounting holes near the center of the contact plate, then remove the board before drilling. Countersink those fasteners too. Bolt the board under the plate with its Z axis perpendicular to the ceiling and route the wires out the open side. Install the tee nut from the top of the fixed base, with its threads accessible from below. Check that the stand screw grips the nut securely and clears the moving board.
3. **Assemble the head.** Feed each guide screw down through the contact plate, one spring, and the fixed base. Add a washer and locknut below. Adjust the nuts until the plate sits level, the springs stay captured, and the plate returns smoothly after a few millimeters of travel. Verify that the board and wires clear the base throughout that travel. Round and sand the plate edges, wipe away the dust, and cover the contact face with smooth film. Run a fingertip across the face to check for proud screws, burrs, or trapped grit.
4. **Set it up at low height first.** Screw the base onto the stand, secure the ESP32 just below the head, and tie off the cables with a small slack loop at the sensor. Check the fasteners and travel at waist height. Spread and lock the legs, add ballast, and keep the stand out of walkways.
5. **Make ceiling contact.** Raise the head slowly until the plate lightly and evenly touches. Lock the stand at the first position that gives steady contact. Leave travel in the springs and avoid jacking the ceiling upward. If the plate needs more force to sit flat, lower the stand and correct the head alignment first. Lower the head before shifting the stand sideways.

The film protects the paint from the plate surface. Its thickness and the spring fixture affect how vibrations reach the sensor. Keep the same head and setup when comparing readings. [Accelerometer mounting guide](https://www.pcb.com/resources/technical-information/mounting)

## ESP32 wiring

These GPIO assignments are for the ESP32-C3-DevKitM-1. Match the evaluation board's pin-1 marks to Figures 5 and 8 before wiring. Disconnect USB while wiring. [ESP32 board guide](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32c3/esp32-c3-devkitm-1/user_guide.html) · [EVAL-ADXL355Z board guide](https://www.analog.com/media/en/technical-documentation/user-guides/eval-adxl354-355-ug-1030.pdf)

| ESP32-C3 | EVAL-ADXL355Z |
| --- | --- |
| 3V3 | P1 pin 1 (VDDIO) and pin 3 (VDD) |
| GND | P1 pin 5, GND |
| GPIO4 | P2 pin 4, SCLK |
| GPIO5 | P2 pin 5, MISO |
| GPIO6 | P2 pin 6, MOSI |
| GPIO7 | P2 pin 2, CS |
| GPIO10 (optional for future interrupt-based sampling) | P1 pin 6, DRDY |

Leave the V1P8ANA and V1P8DIG test connections open when using the board's internal regulators. Use short sensor wires and keep the longer run on USB. The sketch verifies the device ID, configures ±2 g and a nominal 500 Hz output rate, and reads X, Y, and Z whenever the sensor reports fresh data. [ADXL355 datasheet](https://www.analog.com/media/en/technical-documentation/data-sheets/adxl354_adxl355.pdf)

## Flash, record, and plot

1. With USB unplugged, wire the sensor using the table above. For the first test, leave the boards on the bench.
2. In Arduino IDE, install **esp32 by Espressif Systems** using Boards Manager. Open the [ceiling vibration logger sketch](arduino/ceiling_vibration_logger/ceiling_vibration_logger.ino). Select **ESP32C3 Dev Module**, the board's USB serial port, and **USB CDC On Boot → Disabled** for the DevKitM-1's onboard USB-to-UART bridge. Upload the sketch. [Arduino-ESP32 installation](https://docs.espressif.com/projects/arduino-esp32/en/latest/installing.html)
3. Open Serial Monitor at **230400 baud**, then press **RESET** on the board. You should see `uptime_us,x_counts,y_counts,z_counts` followed by numeric rows. Slowly tilt the sensor and watch gravity shift between axes. If the device ID fails, unplug USB and recheck the 3.3 V supply, ground, and SPI pins. Close Serial Monitor before using Python.
4. From this project's directory, create a virtual environment, install the dependencies, and list serial ports.

   ```sh
   python3 -m venv .venv
   source .venv/bin/activate
   python -m pip install -r requirements.txt
   python -m serial.tools.list_ports
   ```

   On Windows PowerShell, use `py -m venv .venv` and `.venv\Scripts\Activate.ps1` for the first two commands.
5. Replace `PORT` with the listed device, such as `/dev/cu.usbserial-0001` on macOS, `/dev/ttyUSB0` on Linux, or `COM5` on Windows.

   ```sh
   python log_acceleration.py record PORT bench.csv --seconds 10
   python log_acceleration.py plot bench.csv bench.png
   ```

   The CSV stores board uptime, elapsed seconds, and X/Y/Z acceleration in g, including gravity. The PNG subtracts each axis's median and displays the result in milli-g (mg). Expect roughly 5,000 samples in ten seconds when the stream keeps up. Timing gaps flag sample intervals over 3 ms. Use a fresh filename for each run.

## Verify the mount before logging events

1. At the ceiling, run the same record and plot commands with `contact.csv` and `contact.png`. Capture a quiet baseline with the plate touching. Have a helper gently tap a nearby ceiling spot if it is safely within reach. Keep clear of the stand. Use the same spot for both recordings.
2. Lower the head a few millimeters and repeat into `stand-only.csv` and `stand-only.png`. The tap should be easier to distinguish with the plate touching. Then walk near the stand in both configurations to see how much floor vibration reaches the sensor.
3. Repeat the contact setup and compare traces. If the response varies substantially between setups, check for loose guide screws, cable pull, stand wobble, or a rocking plate before comparing positions.
4. Keep a timestamped log during a few thumps you hear. Plot the samples and mark those times, then compare their peaks with the quiet baseline. That gives you a practical first test of whether this mount works on your ceiling.

This fixture has yet to be tested on a physical ceiling. Treat the first session as a fit and signal check. Compare readings as relative ceiling vibration at a given spot.

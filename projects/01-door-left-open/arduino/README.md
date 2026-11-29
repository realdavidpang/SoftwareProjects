# Door-left-open reminder on Arduino Uno R3

Use an **Arduino Uno R3**, Arduino IDE 2, a USB-B data cable, and the reed switch, LED, passive piezo disc, and resistors from the Pico build. The sketch uses built-in Arduino functions. Allow about 1–2 hours after IDE setup.

## Wiring

| Part | Uno R3 connection |
|---|---|
| Normally-open reed switch | Between D2 and GND. A nearby magnet closes the switch. |
| LED | D9 → 330 Ω resistor → anode. Cathode → GND. |
| Passive piezo disc | D8 → 220 Ω resistor → marked + lead. Other lead → GND. |

## Learn in four passes

1. **Upload Blink.** In Arduino IDE, choose **Arduino Uno** and its USB port. Open **File → Examples → 01.Basics → Blink** and click **Upload**. Look for the onboard LED to blink.

   ![Upload Arduino Blink. Arduino Uno: Select the board and USB port. Examples > Blink: Open and upload the sketch. Onboard LED: Look for repeated blinks](images/step-01.png)

2. **Read the switch.** Unplug USB, wire the reed switch, and reconnect. Open [the sketch](door_left_open/door_left_open.ino), upload it, and open Serial Monitor at **9600 baud**. Near the magnet, the monitor should say `closed`. Move it away to get `open`.

   ![Connect the reed switch to the Uno. Uno D2 to Normally-open reed switch to GND. Magnet nearby to Serial shows closed. Magnet away to Serial shows open](images/step-02.png)

3. **Connect the light.** Unplug USB and add the external LED. Reconnect and confirm the light turns on only while the switch is open.

   ![Add the light and check both switch states. Uno D9 to 330 ohms to LED (anode to cathode) to GND. Door open to LED on. Door shut to LED off](images/step-03.png)

4. **Add the alarm.** Unplug USB and add the piezo. Set `ENABLE_BUZZER = true`, upload, and test the three-second delay. Closing the door should stop the sound promptly. Change `ALARM_DELAY_MS` to `30000` once the bench test passes.

   ![Add the piezo and enable the alarm. With USB unplugged: D8 to piezo through 220 ohms. ENABLE_BUZZER: Set true and upload. Test 3 seconds: Then set 30000 ms](images/step-04.png)

Read the sketch in that same order. `INPUT_PULLUP` makes the open switch read high. Debouncing filters brief contact changes. `millis()` lets the program time the alarm while continuing to read the switch.

[Official Arduino Uno R3 setup](https://docs.arduino.cc/tutorials/uno-rev3/getting-started/)

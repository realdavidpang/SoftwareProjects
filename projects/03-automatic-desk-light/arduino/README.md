# Automatic desk light on Arduino Uno R3

Use an **Arduino Uno R3**, Arduino IDE 2, a USB-B data cable, and the photoresistor, LED, and resistors from the Pico build. The sketch uses built-in Arduino functions. Allow about 2–3 hours after IDE setup.

## Wiring

| Part | Uno R3 connection |
|---|---|
| Light divider | Uno 5V → photoresistor → A0 junction → 10 kΩ resistor → GND. |
| LED | D9 → 330 Ω resistor → anode. Cathode → GND. |

## Learn in four passes

1. **Read light.** With USB unplugged, wire the divider. Plug in the Uno, select the board and port in Arduino IDE, then open and upload [the sketch](automatic_desk_light/automatic_desk_light.ino). Open Serial Monitor at **9600 baud** and confirm the reading drops when you cover the sensor.
2. **Calibrate.** Note the covered and room-light readings. Set `DARK_RAW` and `BRIGHT_RAW` to those values and upload again. The printed PWM value should go up when the room gets darker.
3. **Light the LED.** Unplug USB and wire the LED. Reconnect, set `ENABLE_LED = true`, and upload. Aim the sensor away from the LED and test the two light levels again.
4. **Compare smoothing.** Set `SMOOTHING_DIVISOR` to 1 and wave your hand over the sensor. Compare against 8 and choose the response that looks best.

`analogRead()` measures the voltage at the resistor junction. `analogWrite()` changes how much of each PWM cycle the LED is on.

[Official Arduino Uno R3 pin guide](https://docs.arduino.cc/tutorials/uno-rev3/board-anatomy)

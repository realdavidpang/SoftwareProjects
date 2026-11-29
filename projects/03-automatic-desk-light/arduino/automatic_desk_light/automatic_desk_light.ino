#include <Arduino.h>

constexpr uint8_t SENSOR_PIN = A0;
constexpr uint8_t LED_PIN = 9;          // D9 supports PWM on the Uno R3.
constexpr int DARK_RAW = 150;          // Replace with your covered reading.
constexpr int BRIGHT_RAW = 800;        // Replace with your room-light reading.
constexpr bool ENABLE_LED = false;    // First get reliable readings.
constexpr int SMOOTHING_DIVISOR = 8;   // Set to 1 to see the unfiltered response.
static_assert(DARK_RAW < BRIGHT_RAW, "Bright reading must exceed dark reading.");
static_assert(SMOOTHING_DIVISOR > 0, "Use a positive smoothing divisor.");

float filtered;
unsigned long lastPrint;

void setup() {
  pinMode(LED_PIN, OUTPUT);
  Serial.begin(9600);
  filtered = analogRead(SENSOR_PIN);
  lastPrint = millis();
}

void loop() {
  const int raw = analogRead(SENSOR_PIN);  // Uno R3 readings range from 0 to 1023.
  filtered += (raw - filtered) / SMOOTHING_DIVISOR;

  // Bright room = dim LED. Constrain the input before mapping it to 0-255.
  const int reading = constrain(static_cast<int>(filtered), DARK_RAW, BRIGHT_RAW);
  const int duty = map(reading, DARK_RAW, BRIGHT_RAW, 255, 0);
  analogWrite(LED_PIN, ENABLE_LED ? duty : 0);

  const unsigned long now = millis();
  if (now - lastPrint >= 300) {
    lastPrint = now;
    Serial.print(F("raw: "));
    Serial.print(raw);
    Serial.print(F("  PWM: "));
    Serial.println(duty);
  }
  delay(20);
}

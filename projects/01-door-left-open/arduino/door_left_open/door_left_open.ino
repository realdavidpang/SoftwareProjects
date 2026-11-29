#include <Arduino.h>

constexpr uint8_t REED_PIN = 2;
constexpr uint8_t LED_PIN = 9;
constexpr uint8_t PIEZO_PIN = 8;
constexpr unsigned long DEBOUNCE_MS = 40;
constexpr unsigned long ALARM_DELAY_MS = 3000;  // After testing, try 30000.
constexpr bool ENABLE_BUZZER = false;            // Turn on after the LED works.

bool lastReading;
bool stableOpen;
bool sounding = false;
unsigned long lastChange;
unsigned long openedAt;

void setup() {
  // The magnet closes the switch when the door shuts, pulling D2 low.
  pinMode(REED_PIN, INPUT_PULLUP);
  pinMode(LED_PIN, OUTPUT);
  pinMode(PIEZO_PIN, OUTPUT);
  Serial.begin(9600);
  lastReading = digitalRead(REED_PIN) == HIGH;
  stableOpen = lastReading;
  lastChange = openedAt = millis();
  Serial.println(stableOpen ? F("open") : F("closed"));
}

void loop() {
  const unsigned long now = millis();
  const bool reading = digitalRead(REED_PIN) == HIGH;

  if (reading != lastReading) {
    lastReading = reading;
    lastChange = now;
  }
  // Let the contact settle before treating it as a real change.
  if (reading != stableOpen && now - lastChange >= DEBOUNCE_MS) {
    stableOpen = reading;
    openedAt = now;
    Serial.println(stableOpen ? F("open") : F("closed"));
  }

  digitalWrite(LED_PIN, stableOpen ? HIGH : LOW);
  // Compare elapsed time so closing the door can silence the alarm promptly.
  const bool shouldSound = ENABLE_BUZZER && stableOpen &&
                           now - openedAt >= ALARM_DELAY_MS;
  if (shouldSound != sounding) {
    sounding = shouldSound;
    if (sounding) {
      tone(PIEZO_PIN, 2500);
    } else {
      noTone(PIEZO_PIN);
    }
  }
}

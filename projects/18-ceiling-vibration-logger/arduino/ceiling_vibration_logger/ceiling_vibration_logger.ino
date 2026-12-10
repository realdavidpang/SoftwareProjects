#include <SPI.h>
#include <esp_timer.h>

constexpr int SCLK_PIN = 4;
constexpr int MISO_PIN = 5;
constexpr int MOSI_PIN = 6;
constexpr int CS_PIN = 7;
constexpr unsigned long SERIAL_BAUD = 230400;

constexpr uint8_t PART_ID = 0x02;
constexpr uint8_t STATUS = 0x04;
constexpr uint8_t XDATA3 = 0x08;
constexpr uint8_t FILTER = 0x28;
constexpr uint8_t RANGE = 0x2C;
constexpr uint8_t POWER_CTL = 0x2D;
constexpr uint8_t DATA_READY = 0x01;
constexpr uint8_t RANGE_2G = 0x01;
constexpr uint8_t FILTER_500_HZ = 0x03;  // 500 Hz output, 125 Hz low-pass corner.
const SPISettings sensorBus(1000000, MSBFIRST, SPI_MODE0);

void readRegisters(uint8_t address, uint8_t *data, size_t length) {
  SPI.beginTransaction(sensorBus);
  digitalWrite(CS_PIN, LOW);
  SPI.transfer((address << 1) | 1);
  for (size_t i = 0; i < length; ++i) {
    data[i] = SPI.transfer(0);
  }
  digitalWrite(CS_PIN, HIGH);
  SPI.endTransaction();
}

uint8_t readRegister(uint8_t address) {
  uint8_t value;
  readRegisters(address, &value, 1);
  return value;
}

void writeRegister(uint8_t address, uint8_t value) {
  SPI.beginTransaction(sensorBus);
  digitalWrite(CS_PIN, LOW);
  SPI.transfer(address << 1);
  SPI.transfer(value);
  digitalWrite(CS_PIN, HIGH);
  SPI.endTransaction();
}

int32_t accelerationCounts(const uint8_t *axis) {
  // The three registers hold a left-aligned signed 20-bit value.
  const int32_t raw = (static_cast<int32_t>(axis[0]) << 12) |
                      (static_cast<int32_t>(axis[1]) << 4) | (axis[2] >> 4);
  return (raw & 0x80000) ? raw - 0x100000 : raw;
}

void setup() {
  Serial.begin(SERIAL_BAUD);
  pinMode(CS_PIN, OUTPUT);
  digitalWrite(CS_PIN, HIGH);
  SPI.begin(SCLK_PIN, MISO_PIN, MOSI_PIN, CS_PIN);
  delay(100);

  if (readRegister(PART_ID) != 0xED) {
    Serial.println("# ADXL355 ID mismatch. Check 3.3 V, ground, and SPI wiring.");
    while (true) {
      delay(1000);
    }
  }

  writeRegister(POWER_CTL, 0x01);  // Enter standby before changing settings.
  // Preserve the unrelated bits in the range register.
  writeRegister(RANGE, (readRegister(RANGE) & 0xFC) | RANGE_2G);
  writeRegister(FILTER, FILTER_500_HZ);
  writeRegister(POWER_CTL, 0x00);
  Serial.println("uptime_us,x_counts,y_counts,z_counts");
}

void loop() {
  if (!(readRegister(STATUS) & DATA_READY)) {
    delay(1);
    return;
  }

  // Read all three axes together as soon as fresh data is reported.
  const auto uptime = static_cast<unsigned long long>(esp_timer_get_time());
  uint8_t axes[9];
  readRegisters(XDATA3, axes, sizeof(axes));
  Serial.printf("%llu,%ld,%ld,%ld\n", uptime,
                static_cast<long>(accelerationCounts(axes)),
                static_cast<long>(accelerationCounts(axes + 3)),
                static_cast<long>(accelerationCounts(axes + 6)));
}

#include <Arduino.h>

void setup() {
  Serial.begin(115200);
}

void loop() {
  float temperature = 28.5;
  float humidity = 65.0;
  float voltage = 3.3;

  Serial.print(temperature);
  Serial.print(",");
  Serial.print(humidity);
  Serial.print(",");
  Serial.println(voltage);

  delay(2000);
}
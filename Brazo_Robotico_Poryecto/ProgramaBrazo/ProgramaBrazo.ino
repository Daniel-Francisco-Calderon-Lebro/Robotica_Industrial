#include <Wire.h>
#include <Adafruit_PWMServoDriver.h>

Adafruit_PWMServoDriver pwm = Adafruit_PWMServoDriver();

const uint16_t SERVO_MIN_US = 500;
const uint16_t SERVO_MAX_US = 2400;
const uint8_t  SERVO_FREQ   = 50;

uint8_t currentAngle = 90;

uint16_t usToTicks(uint16_t us) {
  float pulseLength = 1000000.0 / SERVO_FREQ / 4096.0;
  return (uint16_t)(us / pulseLength);
}

void setServo(uint8_t channel, uint8_t angle) {
  if (angle > 180) angle = 180;
  uint16_t us = map(angle, 0, 180, SERVO_MIN_US, SERVO_MAX_US);
  pwm.setPWM(channel, 0, usToTicks(us));
}

void setup() {
  Serial.begin(115200);
  pwm.begin();
  pwm.setPWMFreq(SERVO_FREQ);
  delay(10);
  setServo(0, currentAngle);
}

void loop() {
  // Escucha comandos del PC: formato "SET:###\n"
  if (Serial.available()) {
    String cmd = Serial.readStringUntil('\n');
    if (cmd.startsWith("SET:")) {
      int angle = cmd.substring(4).toInt();
      angle = constrain(angle, 0, 180);
      currentAngle = angle;
      setServo(0, currentAngle);
      Serial.print("ANGLE:");
      Serial.println(currentAngle);  // responde con el ángulo
    }
  }
}

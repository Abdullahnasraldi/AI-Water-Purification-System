// Arduino sketch to receive simple serial dosing commands like: MOVE 1500
#include <Servo.h>
Servo dosingServo;
const int servoPin = 9;

void setup() {
  Serial.begin(115200);
  dosingServo.attach(servoPin);
  dosingServo.write(0); // closed
}

void loop() {
  if (Serial.available()) {
    String line = Serial.readStringUntil('\n');
    line.trim();
    if (line.startsWith("MOVE")) {
      int spaceIndex = line.indexOf(' ');
      if (spaceIndex > 0) {
        long ms = line.substring(spaceIndex+1).toInt();
        dosingServo.write(90); // open
        delay(ms);
        dosingServo.write(0); // close
        Serial.println("DONE");
      }
    }
  }
}

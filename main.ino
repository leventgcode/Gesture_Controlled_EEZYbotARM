#include <Servo.h>

Servo s1; // Z - sağ sol
Servo s2; // Y - yukarı aşağı
Servo s3; // X - kol
Servo s4; // grip

int z = 90;
int y = 90;
int x = 90;
int grip = 90;

void setup() {
  Serial.begin(9600);

  s1.attach(3);
  s2.attach(5);
  s3.attach(6);
  s4.attach(9);

  s1.write(z);
  s2.write(y);
  s3.write(x);
  s4.write(grip);
}

void loop() {
  if (Serial.available()) {
    String data = Serial.readStringUntil('\n');

    // format: z,y,x,grip
    sscanf(data.c_str(), "%d,%d,%d,%d", &z, &y, &x, &grip);

    s1.write(z);
    s2.write(y);
    s3.write(x);
    s4.write(180-grip);
  }
}

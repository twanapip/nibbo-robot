/*
 * nibbo_motors.ino  v5.3 -  ESP32-C3 super mini: wheels (TB6612FNG), arm servo, battery sense,
 *                           cliff sensors (stops itself at table edges, no brain needed)
 * Commands from the S3 brain (one per line):
 *   "M <left> <right>"  wheel speeds -255..255 (stops if nothing new for 600 ms)
 *   "S <deg>"           arm angle 0 (down) .. 120 (up), moved smoothly
 *   "P"                 ping, answered with "PONG <battery mV> <cliff bits>" (self-test)
 * Sends "B <battery mV>" every 2 s (measured only while the wheels are still) and
 * "C <cliff bits>" when a cliff sensor changes (bit 0 = left, bit 1 = right, 1 = no floor).
 *
 * Arduino IDE: Board "ESP32C3 Dev Module", USB CDC On Boot: Enabled, core 3.x
 * Wiring:
 *   mini GPIO20 (RX) <- S3 GPIO21      mini GPIO21 (TX) -> S3 GPIO19     GND <-> GND
 *   TB6612: AIN1->4 AIN2->5 BIN1->6 BIN2->7, STBY+PWMA+PWMB+VCC->3V3,
 *           VM->battery+ (100 uF across VM/GND), AO -> left motor, BO -> right motor
 *   Servo (SG90/MG90S): signal->GPIO10, red->5 V rail, brown->GND, 470 uF across 5 V/GND at the servo
 *   Battery sense: battery+ -> 100k -> GPIO3 -> 100k -> GND
 *   Cliff sensors (TCRT5000 modules, pointing down at the front corners, ~5 mm off the floor):
 *           left DO->GPIO0, right DO->GPIO1, VCC->3V3 (NOT 5 V), GND->GND
 */
#include <Arduino.h>

#define RX_PIN 20
#define TX_PIN 21
#define L_IN1 4
#define L_IN2 5
#define R_IN1 6
#define R_IN2 7
#define SERVO_PIN 10
#define BAT_PIN 3
#define CLIFF_L_PIN 0
#define CLIFF_R_PIN 1        // module output HIGH = no floor seen
#define INVERT_LEFT  false   // or just swap that motor's wires
#define INVERT_RIGHT false
#define TIMEOUT_MS 600

#define ARM_MIN_US 500       // pulse for 0 deg; tune if your servo buzzes at the ends
#define ARM_MAX_US 1833      // pulse for 120 deg (SG90: ~11.1 us per degree)
#define ARM_DEG_PER_S 250.0f   // calm, quiet lift moves (angry slams still reach ~50 deg in 0.2 s)
#define ARM_RELAX_MS 800     // stop pulses after this long at rest: no buzzing, less current
#define BAT_DIVIDER 2.0f     // 100k / 100k
#define CLIFF_BACK_MS 200    // reverse this long when an edge appears while driving forward

void motorSet(int in1, int in2, int speed, bool invert) {
  if (invert) speed = -speed;
  speed = constrain(speed, -255, 255);
  ledcWrite(in1, speed > 0 ? speed : 0);
  ledcWrite(in2, speed < 0 ? -speed : 0);
}

// ---- cliffs: read every loop; an unplugged sensor reads "no floor" (pull-up), so it fails safe
int cliffBits() { return (digitalRead(CLIFF_L_PIN) ? 1 : 0) | (digitalRead(CLIFF_R_PIN) ? 2 : 0); }
int cliffNow = 0;
uint32_t backUntil = 0;

bool wheelsOn = false;
uint32_t wheelsOffMs = 0;
int cmdL = 0, cmdR = 0;
void drive(int l, int r) {
  if (cliffNow && l + r > 0) l = r = 0;    // never move forward toward an edge; turning and reversing are fine
  cmdL = l; cmdR = r;
  bool on = l || r;
  if (wheelsOn && !on) wheelsOffMs = millis();
  wheelsOn = on;
  motorSet(L_IN1, L_IN2, l, INVERT_LEFT);
  motorSet(R_IN1, R_IN2, r, INVERT_RIGHT);
}

// ---- arm
float armNow = 30, armTarget = 30;
uint32_t armStillSince = 0, armLastMs = 0;
bool armPowered = false;
void armWrite(float deg) {
  uint32_t us = ARM_MIN_US + (uint32_t)(deg / 120.0f * (ARM_MAX_US - ARM_MIN_US));
  ledcWrite(SERVO_PIN, us * 16384 / 20000);   // 50 Hz, 14-bit
  armPowered = true;
}
void armTick() {
  uint32_t now = millis();
  float dt = (now - armLastMs) / 1000.0f;
  armLastMs = now;
  if (armNow != armTarget) {
    float step = ARM_DEG_PER_S * dt;
    armNow = fabsf(armTarget - armNow) <= step ? armTarget : armNow + (armTarget > armNow ? step : -step);
    armWrite(armNow);
    armStillSince = now;
  } else if (armPowered && armNow <= 60 && now - armStillSince > ARM_RELAX_MS) {   // keep holding raised poses against gravity
    ledcWrite(SERVO_PIN, 0);
    armPowered = false;
  }
}

// ---- battery (motors sag the voltage, so only sample when they've been off a while)
float batMv = 0;
int readBattery() {
  if (!wheelsOn && millis() - wheelsOffMs > 120) {     // the brain pauses ~240 ms between moves
    float v = analogReadMilliVolts(BAT_PIN) * BAT_DIVIDER;
    batMv = batMv == 0 ? v : batMv * 0.8f + v * 0.2f;
  }
  return (int)batMv;
}

void setup() {
  Serial.begin(115200);
  for (int p : {L_IN1, L_IN2, R_IN1, R_IN2}) ledcAttach(p, 20000, 8);
  ledcAttach(SERVO_PIN, 50, 14);
  ledcWrite(SERVO_PIN, 0);
  drive(0, 0);
  pinMode(BAT_PIN, INPUT);
  pinMode(CLIFF_L_PIN, INPUT_PULLUP);
  pinMode(CLIFF_R_PIN, INPUT_PULLUP);
  Serial1.begin(115200, SERIAL_8N1, RX_PIN, TX_PIN);
}

char line[32];
int len = 0;
uint32_t lastCmd = 0, lastBat = 0;

void loop() {
  while (Serial1.available()) {
    char c = Serial1.read();
    if (c == '\n') {
      line[len] = 0;
      int l, r, d;
      if (sscanf(line, "M %d %d", &l, &r) == 2) { if (!backUntil) drive(l, r); lastCmd = millis(); }
      else if (sscanf(line, "S %d", &d) == 1) { armTarget = constrain(d, 0, 120); if (!armPowered) armWrite(armNow); armStillSince = millis(); }
      else if (line[0] == 'P') Serial1.printf("PONG %d %d\n", readBattery(), cliffBits());
      len = 0;
    } else if (len < (int)sizeof(line) - 1) line[len++] = c;
  }
  int c = cliffBits();
  if (c != cliffNow) {
    bool wasForward = cmdL + cmdR > 0;
    cliffNow = c;
    Serial1.printf("C %d\n", c);
    if (c && wasForward) { drive(-170, -170); backUntil = millis() + CLIFF_BACK_MS; }   // reflex: back off the edge
  }
  if (backUntil && (int32_t)(millis() - backUntil) > 0) { backUntil = 0; drive(0, 0); }
  if (wheelsOn && !backUntil && millis() - lastCmd > TIMEOUT_MS) drive(0, 0);
  armTick();
  if (millis() - lastBat > 2000) { lastBat = millis(); Serial1.printf("B %d\nC %d\n", readBattery(), cliffNow); }   // repeat edges too, in case the brain missed one
  delay(5);
}

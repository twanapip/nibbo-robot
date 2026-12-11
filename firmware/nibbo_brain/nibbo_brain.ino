/*
 * nibbo_brain.ino  v4.5 -  fully offline "Nibbo" brain for the ESP32-S3 CAM
 * ---------------------------------------------------------------------------
 * Everything runs on the chip. No Wi-Fi, no cloud, no PC needed after flashing.
 *
 * SENSES  camera: people (skin colour) + movement | mic: voices, claps,
 *         double-clap call | MPU6050/6500: shaken, bumped, tipped over |
 *         TTP223: petting
 * AVOIDS  VL53L0X laser distance sensor: stops before driving into things
 * EDGES   2 cliff sensors on the wheel board stop it at table edges by themselves;
 *         the brain feels the scare and learns to stay away. Free-fall (being
 *         dropped / falling) is felt with the IMU and stops everything at once.
 * ARM     SG90/MG90S servo lift (on the wheel board): moves with its mood,
 *         lifts when petted, waves when it shows off
 * BATTERY reads the battery (wheel board); gets sleepy when low, rests when empty
 * FEELS   happiness + energy -> neutral, curious, happy, excited, sad, bored,
 *         sleepy, startled, dizzy, scared  (eyes on the OLED + beeps)
 * PLAYS   peek-a-boo (hide and reappear!), double clap = "come play",
 *         wiggle-and-beep to ask for attention
 * THINKS  Q-learning: reward = "did that make me happier?" + curiosity bonus
 *         for trying new things, - penalty for bumping into walls.
 *         State = where the person is x hearing someone x current mood.
 * DREAMS  every experience is saved to the SD card; while asleep it replays
 *         random old memories and keeps learning from them.
 * TESTS   send 't' over serial (the web app does this): checks every part and
 *         explains wrong wiring.
 *
 * Arduino IDE: Board "ESP32S3 Dev Module", PSRAM "OPI PSRAM", Flash Size 16MB,
 *              Partition "16M Flash (3MB APP/9.9MB FATFS)", USB CDC On Boot: Disabled
 * Libraries: "Adafruit SSD1306" (+ Adafruit GFX), "VL53L0X" by Pololu. Arduino-ESP32 core 3.x.
 *
 * WIRING (3.3 V logic, ALL grounds together)
 *   OLED SSD1306 0.96"     SDA 41  SCL 42  VCC 3V3
 *   MPU6050/6500           SDA 41  SCL 42  VCC 3V3   (mount flat, chip up)
 *   VL53L0X (obstacles)    SDA 41  SCL 42  VIN 3V3   (front, facing forward, ~3 cm up)
 *   INMP441 mic            SCK 1   WS 2    SD 3   L/R->GND  VDD 3V3
 *   MAX98357A amp          BCLK 45 LRC 46  DIN 47  VIN 5V
 *   TTP223 touch           OUT 14  VCC 3V3
 *   Super mini (motors)    S3 GPIO21 -> mini GPIO20 ;  mini GPIO21 -> S3 GPIO19
 *                          (arm servo and battery sense are wired to the super mini)
 *
 * Serial (115200): f=show all 19 eye expressions  t=self-test  r=reset brain  p=pause  s=save  q=Q-table
 *                  e=exploit only  m=mic levels  i=info
 */

#include <Arduino.h>
#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>
#include <VL53L0X.h>
#include <ESP_I2S.h>
#include "esp_camera.h"
#include "FS.h"
#include "SD_MMC.h"

#define FW_VERSION "nibbo-brain 4.5"

// ============================ PINS ==========================================
#define I2C_SDA    41
#define I2C_SCL    42
#define MIC_SCK    1
#define MIC_WS     2
#define MIC_SD     3
#define SPK_BCLK   45
#define SPK_LRC    46
#define SPK_DIN    47
#define MOTOR_TX   21
#define MOTOR_RX   19
#define TOUCH_PIN  14

#define SD_CLK 39
#define SD_CMD 38
#define SD_D0  40

#define XCLK_GPIO_NUM  15
#define SIOD_GPIO_NUM  4
#define SIOC_GPIO_NUM  5
#define Y9_GPIO_NUM    16
#define Y8_GPIO_NUM    17
#define Y7_GPIO_NUM    18
#define Y6_GPIO_NUM    12
#define Y5_GPIO_NUM    10
#define Y4_GPIO_NUM    8
#define Y3_GPIO_NUM    9
#define Y2_GPIO_NUM    11
#define VSYNC_GPIO_NUM 6
#define HREF_GPIO_NUM  7
#define PCLK_GPIO_NUM  13

// ============================ TUNING ========================================
#define OLED_W 128
#define OLED_H 64

#define DRIVE_SPEED 120       // gentle, lifelike moves (same distance as before, just smoother)
#define TURN_SPEED  110
#define ACTION_MS   300
#define EXPRESS_COOL 15000    // shows off at most once per 15 s
#define EMO_HOLD     3000     // a mood face stays at least this long

#define ALPHA      0.20f
#define GAMMA      0.90f
#define EPS_START  1.00f
#define EPS_MIN    0.05f
#define EPS_DECAY  0.997f
#define EPS_BORED  0.30f     // explore more when bored
#define SAVE_EVERY 50
#define DREAM_BATCH 25       // memories replayed per sleep tick

#define MOOD_REWARD   5.0f
#define CURIOSITY     0.20f  // bonus for rarely tried (state, action)
#define R_STEP       -0.02f
#define R_BACK       -0.05f
#define R_FACING      0.3f
#define R_CLOSE_FACE  0.5f
#define R_TOO_CLOSE  -0.5f
#define R_LOST       -0.5f
#define R_BUMP       -1.0f
#define R_BLOCKED    -0.5f   // tried to drive into something the laser saw
#define R_CLIFF      -1.5f   // found a table edge
#define R_FALL       -3.0f   // actually fell

#define FREEFALL_G   0.35f   // total acceleration below this = falling

#define TOF_STOP_MM  80      // reflex: no forward driving closer than this
#define BAT_LOW_MV   3450    // sleepy, asks to be charged
#define BAT_EMPTY_MV 3300    // stops moving to protect the cells

#define MIN_PERSON  0.01f
#define NEAR_FRAC   0.06f
#define TOO_CLOSE   0.45f
#define MIN_MOTION  0.02f

#define VOICE_X  2.5f
#define LOUD_X   8.0f

#define SHAKE_G    0.9f
#define SHAKE_DPS  300.0f
#define GYRO_LSB   32.8f     // LSB per deg/s at +-1000 dps
#define ACC_LSB    8192.f    // LSB per g at +-4 g
#define BUMP_G     0.6f
#define TILT_Z     0.5f

// ============================ TYPES / GLOBALS ===============================
enum Emotion { NEUTRAL, CURIOUS, HAPPY, EXCITED, SAD, BORED, SLEEPY, STARTLED, DIZZY, SCARED, FRUSTRATED, FOCUSED,
               ANGRY, SUSPICIOUS, AWE, SQUINT, WORRIED, ANNOYED, N_EMO };
const char *EMO_NAMES[N_EMO] = {"neutral", "curious", "happy", "excited", "sad",
                                "bored", "sleepy", "startled", "dizzy", "scared", "frustrated", "focused",
                                "angry", "suspicious", "awe", "squint", "worried", "annoyed"};
enum Action { A_FORWARD, A_BACK, A_LEFT, A_RIGHT, A_WAIT, A_EXPRESS, N_ACTIONS };
const char *ACTION_NAMES[N_ACTIONS] = {"FWD", "BACK", "LEFT", "RIGHT", "WAIT", "EXPRESS"};

// state = position(8) + 8*heard(2) + 16*mood(3)
#define N_STATES 48

struct Vision { bool person; float px, pfrac; bool motion; float mx; uint16_t dist; };
struct Memory { uint8_t s, a, s2, pad; float r; };
struct EyeCfg { float ox, oy, h, w, st, sb, rt, rb; };     // one eye: offset, size, slopes, corner radii
// a voice personality: base pitch, range, syllables, length, contour, warble, brightness (FM)
struct Voice { int16_t base; uint8_t range, n0, n1; int16_t ms0, ms1; uint8_t contour; float wHz, wD, bright, ratio; };

float    Q[N_STATES][N_ACTIONS];
uint16_t visits[N_STATES][N_ACTIONS];
float epsilon = EPS_START;
uint32_t stepCount = 0, dreamCount = 0;
bool paused = false, sdOK = false, camOK = false;

float valence = 0.0f, energy = 0.6f;
int   lonelySteps = 0;
volatile float anger = 0;                    // builds up with bumps and shakes, fades away
bool  sleeping = false;
int   lastSeenSide = 1;
uint32_t personLostMs = 0, lastPeekMs = 0;

volatile int      emotion = NEUTRAL;
volatile uint32_t emoSince = 0;            // when the current feeling started
volatile bool     emoReact = false;        // it is a reaction to an event (snaps in, always voiced)
volatile float    thinkLook = 0, thinkAlt = 0;          // where the eyes look while it decides
volatile uint32_t thinkUntil = 0, thinkAltUntil = 0;
volatile bool     motionSeen = false;
bool lastRandom = false;
volatile float    lookX = 0;
volatile bool     personSeen = false;
volatile bool     tilted = false, driving = false, testing = false;
volatile uint32_t lastShakeMs = 0, lastBumpMs = 0, lastLoudMs = 0, lastVoiceMs = 0;
volatile uint32_t lastClap2Ms = 0, lastPetMs = 0, muteUntil = 0;
volatile uint32_t lastCliffMs = 0, lastFallMs = 0, lastGreetMs = 0, lastAnnoyedMs = 0, lastExpressMs = 0;
volatile int      cliffBits = 0;                 // from the wheel board: bit0 left, bit1 right = no floor
volatile float    micLevel = 0, noiseFloor = 0;
volatile float    gyroZ = 0, accZ = 1;      // latest IMU reading (deg/s, g)
volatile uint16_t tofMm = 9999;           // distance ahead, 9999 = nothing / no sensor
volatile int      batMv = 0;              // from the wheel board, 0 = unknown
uint8_t oledAddr = 0x3C, mpuAddr = 0x68;
bool imuOK = false, oledOK = false, tofOK = false;
VL53L0X tof;

Adafruit_SSD1306 display(OLED_W, OLED_H, &Wire, -1);
I2SClass mic, spk;
#define SPK_RATE 16000

// ============================ MOTORS (via super mini) =======================
void drive(int l, int r) {
  driving = (l || r);
  if (driving) muteUntil = millis() + ACTION_MS + 150;   // motor noise; stopping must not deafen it
  Serial1.printf("M %d %d\n", l, r);
}

int armDeg = -1;
void arm(int deg) {
  static uint32_t sentAt = 0;
  if (deg == armDeg && millis() - sentAt < 1000) return;
  armDeg = deg; sentAt = millis();
  Serial1.printf("S %d\n", deg);
}

// Arm (lift) angle at time t (s), `since` s after the feeling began: 0 = down, 120 = up.
// Calm moods move slowly or rest (servo quiet); big gestures only at the start of a feeling,
// like a little forklift. Same as armAngle() in the simulator. Sent from the face task.
int armAngle(int emo, float t, bool pet, bool express, float since) {
  auto w = [&](float f) { return sinf(2 * PI * f * t); };
  auto sq = [&](float f) { return w(f) > 0 ? 1.0f : 0.0f; };
  float d = 0;
  if (express) d = 80 + 20 * w(1.6f);                 // shows off: waves
  else if (pet) d = 100 + 10 * w(1);                  // being petted: lifts and sways
  else switch (emo) {
    case CURIOUS: d = 40; break;                      case HAPPY: d = 50 + 8 * w(0.4f); break;
    case EXCITED: d = since < 2 ? 80 + 20 * w(1.5f) : 70; break;
    case SAD: case SLEEPY: d = 0; break;              case BORED: d = 10; break;
    case STARTLED: d = 110; break;                    case DIZZY: d = 50 + 20 * w(0.6f); break;
    case SCARED: d = 110 + 3 * w(5); break;           // up in front of its face, trembling a little
    case FRUSTRATED: d = since < 0.8f ? 45 - 35 * since / 0.8f : 10; break;   // one drop
    case ANGRY: d = since < 1.4f ? 40 + 50 * sq(1.5f) : 30; break;            // two slams, then sulks
    case AWE: d = 100; break;                         case SQUINT: d = 15; break;
    case WORRIED: d = 35 + 3 * w(1.5f); break;        case ANNOYED: d = since < 1 ? 10 + 15 * sq(1.5f) : 10; break;
    default: d = 0; break;                            // neutral, focused, suspicious: resting, servo quiet
  }
  return (int)lroundf(d);
}

// Lines from the wheel board: "B <mV>" battery, "PONG <mV>" ping answer
String linkLine;
bool readLink(String &out) {
  while (Serial1.available()) {
    char c = Serial1.read();
    if (c == '\n') { out = linkLine; out.trim(); linkLine = ""; return true; }
    if (linkLine.length() < 40) linkLine += c;
  }
  return false;
}
void pollLink() {
  String l;
  while (readLink(l)) {
    if (l.startsWith("B ")) batMv = l.substring(2).toInt();
    else if (l.startsWith("C ")) { int nb = l.substring(2).toInt(); if (nb & ~cliffBits) lastCliffMs = millis(); cliffBits = nb; }   // new edge only
  }
}
bool batteryLow()   { return batMv > 1000 && batMv < BAT_LOW_MV; }   // <1000 = sense wire missing
bool batteryEmpty() { return batMv > 1000 && batMv < BAT_EMPTY_MV; }

// ============================ SOUND =========================================
// One syllable: exponential pitch glide f0 -> f1, FM tone (brightness, ratio), optional warble,
// soft attack/release so it never clicks.
void syl(float f0, float f1, int ms, float wHz = 0, float wD = 0, float bright = 0, float ratio = 2, float vol = 0.3f) {
  static int16_t buf[256];
  int total = max(1, SPK_RATE * ms / 1000), atk = SPK_RATE / 160, rel = total * 2 / 5;
  float pc = 0, pm = 0;
  muteUntil = millis() + ms + 200;
  for (int i = 0; i < total;) {
    int n = min(256, total - i);
    for (int k = 0; k < n; k++, i++) {
      float tt = (float)i / total, f = f0 * powf(f1 / f0, tt);
      if (wD) f *= 1 + wD * sinf(2 * PI * wHz * i / SPK_RATE);
      pc += 2 * PI * f / SPK_RATE;          if (pc > 2 * PI) pc -= 2 * PI;
      pm += 2 * PI * f * ratio / SPK_RATE;  if (pm > 2 * PI) pm -= 2 * PI;
      float x = sinf(pc + bright * sinf(pm));
      float env = min(1.0f, min((float)i / atk, (float)(total - i) / rel));
      buf[k] = (int16_t)(x * env * vol * 32767);
    }
    spk.write((uint8_t *)buf, n * 2);
  }
}
void chirp(float f0, float f1, int ms, float vol = 0.3f) { syl(f0, f1, ms, 0, 0, 0, 2, vol); }   // plain test tone

// Nibbo's voice: it babbles little made-up "words", fresh every time. Same table and
// generator as VOICE / babble() in the simulator.
//  base range syl  ms     contour(0 rise 1 fall 2 rise-fall 3 any)  warble Hz/depth  bright ratio
static const Voice V_HAPPY={750,7,2,3,70,120,0,0,0,.8f,2},      V_EXCITED={900,10,3,5,50,80,0,0,0,1,2},
  V_SAD={450,5,1,2,250,400,1,6,.03f,.3f,2},       V_CURIOUS={600,6,1,2,100,180,0,0,0,.6f,2},
  V_BORED={380,3,1,2,200,300,1,0,0,1.5f,.5f},     V_SLEEPY={350,6,1,1,450,600,2,0,0,.3f,2},
  V_STARTLED={1300,8,1,1,80,110,0,0,0,1.2f,2},    V_DIZZY={700,8,3,3,120,160,3,9,.06f,.6f,2},
  V_SCARED={1100,3,3,4,50,70,1,12,.06f,.8f,2},    V_FRUSTRATED={330,4,2,2,100,180,1,0,0,2,.5f},
  V_ANGRY={200,3,2,2,120,220,1,30,.04f,2.5f,.5f}, V_SUSPICIOUS={400,2,1,1,250,250,3,5,.05f,1.2f,.5f},
  V_AWE={550,8,2,2,200,300,0,6,.03f,.4f,2},       V_SQUINT={480,2,1,1,120,120,1,0,0,1.5f,.5f},
  V_WORRIED={650,3,2,2,140,180,1,8,.07f,.5f,2},   V_ANNOYED={300,3,1,1,130,130,1,0,0,2,.5f},
  V_HELLO={700,9,3,3,90,140,2,0,0,.8f,2},         V_GIGGLE={1000,8,4,4,50,60,2,0,0,.9f,2},
  V_SHOWOFF={650,9,2,2,90,110,2,0,0,.9f,2},       V_BUMP={300,4,1,1,110,110,1,0,0,1.8f,.5f},
  V_EDGE={1200,6,2,2,80,100,1,10,.05f,.8f,2},     V_FALL={1600,24,1,1,450,450,1,0,0,1,2};

float rnd(float a, float b) { return a + (b - a) * (esp_random() % 10000) / 10000.0f; }
void babble(const Voice &v) {
  int n = lroundf(rnd(v.n0, v.n1));
  float f = v.base * powf(2, rnd(-v.range, v.range) / 24);
  for (int i = 0; i < n; i++) {
    int ms = rnd(v.ms0, v.ms1);
    int dir = v.contour == 0 ? 1 : v.contour == 1 ? -1 : v.contour == 2 ? (i % 2 ? -1 : 1) : (esp_random() % 2 ? 1 : -1);
    float f1 = max(80.0f, f * powf(2, dir * rnd(0.4f, 1) * v.range / 12));
    syl(f, f1, ms, v.wHz, v.wD, v.bright, v.ratio);
    delay(rnd(20, 45));
    f = v.base * powf(2, rnd(-v.range, v.range) / 24) * (v.contour == 0 ? 1 + i * 0.06f : 1);
  }
}
// Nibbo talks now and then, not on every change
uint32_t lastSayMs = 0;
bool sayBudget(uint32_t gap) { if (millis() - lastSayMs < gap) return false; lastSayMs = millis(); return true; }
void giggle() { babble(V_GIGGLE); }
void hello()  { babble(V_HELLO); }

void emotionSound(int e) {
  static const Voice *const V[N_EMO] = {nullptr, &V_CURIOUS, &V_HAPPY, &V_EXCITED, &V_SAD, &V_BORED, &V_SLEEPY,
    &V_STARTLED, &V_DIZZY, &V_SCARED, &V_FRUSTRATED, nullptr, &V_ANGRY, &V_SUSPICIOUS, &V_AWE, &V_SQUINT, &V_WORRIED, &V_ANNOYED};
  if (V[e]) babble(*V[e]);
}

// Feelings that react to an event switch the face at once; the rest are moods (held, see EMO_HOLD)
bool isReaction(int e) {
  return e == SCARED || e == WORRIED || e == ANGRY || e == DIZZY || e == AWE || e == ANNOYED ||
         e == STARTLED || e == FRUSTRATED || e == SQUINT || e == EXCITED;
}
void setEmotion(int e) {
  if (e == emotion) return;
  bool react = isReaction(e);
  emotion = e; emoSince = millis(); emoReact = react;
  if (e == FOCUSED || e == NEUTRAL || e == SUSPICIOUS || e == SQUINT) return;        // quiet feelings
  bool urgent = e == STARTLED || e == SCARED || e == ANGRY;
  if (react ? (urgent || sayBudget(1500)) : (millis() - lastSayMs >= 8000 && esp_random() % 100 < 35)) {
    lastSayMs = millis(); emotionSound(e);                                         // moods: only sometimes
  }
}

// ============================ EYES (OLED) ===================================
// Expressive eyes, ported from "esp32-eyes" by Alastair Aitchison / Playful Technology
// (based on ESP32_Faces by Luis Llamas), AGPL-3.0: https://github.com/playfultechnology/esp32-eyes
// Each eye is a rounded box with its own corner radii and slanted top/bottom edges.
static const EyeCfg PRESETS[] = {
  {0,0,40,40,0,0,8,8},        {0,0,10,40,0,0,10,0},      {0,0,8,40,0,0,8,0},       {0,0,15,40,-0.5f,0,1,10},   // 0 normal 1 happy 2 glee 3 sad
  {0,0,25,40,-0.1f,0,6,10},   {0,0,35,40,-0.2f,0,6,10},  {0,0,14,40,0.2f,0,3,1},   {0,0,12,40,0,0,0,10},       // 4 worried 5 worried' 6 focused 7 annoyed
  {0,0,5,40,0,0,0,4},         {-2,0,45,45,0,0,16,16},    {0,0,40,40,0,0,10,10},    {0,-6,26,40,0.3f,0,1,10},   // 8 annoyed' 9 surprised 10 skeptic 11 skeptic'
  {3,-5,12,40,0,0,0,10},      {3,0,12,40,0,0,1,10},      {3,-3,22,40,0,0,1,16},    {0,-2,14,40,-0.5f,-0.5f,3,3}, // 12 frustrated 13 unimpressed 14 unimpr.' 15 sleepy
  {0,-2,8,40,-0.5f,-0.5f,3,3},{0,0,22,40,0,0,8,3},       {0,-3,16,40,0.2f,0,6,3},  {-10,-3,35,35,0,0,8,8},     // 16 sleepy' 17 suspicious 18 susp.' 19 squint
  {5,0,20,20,0,0,5,5},        {-3,0,20,40,0.3f,0,2,12},  {-2,0,30,40,0.4f,0,2,8},  {-3,0,40,40,-0.1f,0,12,8},  // 20 squint' 21 angry 22 furious 23 scared
  {2,0,35,45,-0.1f,0.1f,12,12}, {0,3,44,42,0,0,12,12},   {0,3,38,40,0,0,11,11}};                               // 24 awe 25/26 curious
// The 18 expressions: right-eye preset, left-eye preset, idle motion (0 none, 1 breathe, 2 small bounce, 3 big bounce)
struct Expr { uint8_t r, l, var; const char *name; };
static const Expr EXPRS[] = {
  {0,0,1,"normal"}, {21,21,0,"angry"}, {2,2,3,"glee"}, {1,1,0,"happy"}, {3,3,0,"sad"}, {4,5,0,"worried"},
  {6,6,0,"focused"}, {7,8,0,"annoyed"}, {9,9,0,"surprised"}, {10,11,0,"skeptic"}, {12,12,0,"frustrated"},
  {13,14,0,"unimpressed"}, {15,16,0,"sleepy"}, {17,18,0,"suspicious"}, {19,20,0,"squint"}, {22,22,0,"furious"},
  {23,23,0,"scared"}, {24,24,0,"awe"}, {25,26,1,"curious"}};
#define N_EXPR 19
// Which expression each emotion shows (-1 = dizzy spirals)
static const int8_t EMO_EXPR[N_EMO] = {0, 18, 3, 2, 4, 11, 12, 8, -1, 16, 10, 0, 1, 9, 17, 14, 5, 7};
volatile int faceDemo = -1;          // >= 0: show this expression (serial 'f' cycles through all 19)

void eyeHLine(int x, int y, int w) { if (w > 0) display.drawFastHLine(x, y, w, SSD1306_WHITE); }
void eyeCorner(int corner, int x0, int y0, int r) {            // 0 TR, 1 TL, 2 BL, 3 BR: midpoint ellipse quarter
  if (r < 2) return;
  int32_t x, y, rr = r * r, f2 = 4 * rr, s;
  bool left = corner == 1 || corner == 2, bottom = corner >= 2;
  auto line = [&](int xx, int yy) { int yp = bottom ? y0 + yy - 1 : y0 - yy; eyeHLine(left ? x0 - xx : x0, yp, xx); };
  for (x = 0, y = r, s = 2 * rr + rr * (1 - 2 * r); rr * x <= rr * y; x++) { line(x, y); if (s >= 0) { s += f2 * (1 - y); y--; } s += rr * (4 * x + 6); }
  for (x = r, y = 0, s = 2 * rr + rr * (1 - 2 * r); rr * y <= rr * x; y++) { line(x, y); if (s >= 0) { s += f2 * (1 - x); x--; } s += rr * (4 * y + 6); }
}
void eyeRect(int x0, int y0, int x1, int y1, uint16_t c) { int l = min(x0, x1), t = min(y0, y1); display.fillRect(l, t, abs(x1 - x0), abs(y1 - y0), c); }
void eyeTri(int x0, int y0, int x1, int y1, uint16_t c) { display.fillTriangle(x0, y0, x1, y1, x1, y0, c); }

void drawEyeShape(int cx, int cy, EyeCfg e) {
  int dt = e.h * e.st / 2, db = e.h * e.sb / 2;
  int rt = e.rt, rb = e.rb, total = e.h + dt - db;
  if (rb > 0 && rt > 0 && total - 1 < rb + rt) { int t2 = (float)rt * (total - 1) / (rb + rt); rb = (float)rb * (total - 1) / (rb + rt); rt = t2; }
  int ox = cx + e.ox, oy = cy + e.oy, h2 = e.h / 2, w2 = e.w / 2;
  int TLy = oy - h2 + rt - dt, TLx = ox - w2 + rt, TRy = oy - h2 + rt + dt, TRx = ox + w2 - rt;
  int BLy = oy + h2 - rb - db, BLx = ox - w2 + rb, BRy = oy + h2 - rb + db, BRx = ox + w2 - rb;
  eyeRect(min(TLx, BLx), min(TLy, TRy), max(TRx, BRx), max(BLy, BRy), 1);
  eyeRect(TRx, TRy, BRx + rb, BRy, 1); eyeRect(TLx - rt, TLy, BLx, BLy, 1);
  eyeRect(TLx, TLy - rt, TRx, TRy, 1); eyeRect(BLx, BLy, BRx, BRy + rb, 1);
  if (e.st > 0) { eyeTri(TLx, TLy - rt, TRx, TRy - rt, 0); eyeTri(TRx, TRy - rt, TLx, TLy - rt, 1); }
  else if (e.st < 0) { eyeTri(TRx, TRy - rt, TLx, TLy - rt, 0); eyeTri(TLx, TLy - rt, TRx, TRy - rt, 1); }
  if (e.sb > 0) { eyeTri(BRx + rb, BRy + rb, BLx - rb, BLy + rb, 0); eyeTri(BLx - rb, BLy + rb, BRx + rb, BRy + rb, 1); }
  else if (e.sb < 0) { eyeTri(BLx - rb, BLy + rb, BRx + rb, BRy + rb, 0); eyeTri(BRx + rb, BRy + rb, BLx - rb, BLy + rb, 1); }
  if (rt > 0) { eyeCorner(1, TLx, TLy, rt); eyeCorner(0, TRx, TRy, rt); }
  if (rb > 0) { eyeCorner(2, BLx, BLy, rb); eyeCorner(3, BRx, BRy, rb); }
}

// Preset as seen by one eye: the left eye is mirrored, and y points down on the screen
EyeCfg eyeTarget(int preset, bool left) {
  EyeCfg c = PRESETS[preset];
  c.ox = left ? -c.ox : c.ox; c.oy = -c.oy;
  if (!left) { c.st = -c.st; c.sb = -c.sb; }
  return c;
}
EyeCfg lerpEye(const EyeCfg &a, const EyeCfg &b, float t) {
  return {a.ox + (b.ox - a.ox) * t, a.oy + (b.oy - a.oy) * t, a.h + (b.h - a.h) * t, a.w + (b.w - a.w) * t,
          a.st + (b.st - a.st) * t, a.sb + (b.sb - a.sb) * t, a.rt + (b.rt - a.rt) * t, a.rb + (b.rb - a.rb) * t};
}

// blink: 0 open .. 1 closed. look: -1 (left) .. 1 (right)
void drawFace(int emo, float look, float blink, int frame) {
  static EyeCfg cur[2] = {PRESETS[0], PRESETS[0]}, from[2], to[2];
  static int shown = -2; static uint32_t t0 = 0;
  uint32_t now = millis();
  int ex = faceDemo >= 0 ? faceDemo : (emo == ANGRY && anger > 4) ? 15 : EMO_EXPR[emo];   // very angry = furious
  display.clearDisplay();
  if (ex < 0) {                                                 // dizzy: spinning spirals
    for (int r = 3 + frame % 5; r < 20; r += 5) { display.drawCircle(40, 32, r, SSD1306_WHITE); display.drawCircle(88, 32, r, SSD1306_WHITE); }
    display.display(); shown = -1; return;
  }
  if (ex != shown) {                                            // start a smooth change: surprises snap (150 ms), moods glide (400 ms)
    for (int i = 0; i < 2; i++) { from[i] = cur[i]; to[i] = eyeTarget(i ? EXPRS[ex].l : EXPRS[ex].r, i); }
    shown = ex; t0 = now;
  }
  float t = min(1.0f, (now - t0) / (emoReact && faceDemo < 0 ? 150.0f : 400.0f)); t = t * t * (3 - 2 * t);
  float wave = 1.0f - 2.0f * fabsf(fmodf(now / (EXPRS[ex].var == 1 ? 3000.0f : 700.0f), 1.0f) * 2 - 1);   // slow breathing / bounce
  for (int i = 0; i < 2; i++) {                                 // i = 0 right eye, 1 left eye
    EyeCfg e = cur[i] = lerpEye(from[i], to[i], t);
    if (EXPRS[ex].var == 1) e.h += wave * (i ? 2 : 3);
    if (EXPRS[ex].var >= 2) e.oy += wave * (EXPRS[ex].var == 3 ? 5 : 2);
    e.ox += look * 20;                                          // look toward what it sees ...
    e.h *= 1 + (i ? -0.2f : 0.2f) * look;                       // ... the nearer eye looks bigger
    if (emo == SCARED && faceDemo < 0 && frame % 3 == 0) e.ox += esp_random() % 2 ? 1 : -1;   // a slight shiver
    float b = blink * blink;                                    // blink: squash to a thin line
    e.h += (2 - e.h) * b; e.st *= 1 - b; e.sb *= 1 - b; e.rt *= 1 - b; e.rb *= 1 - b;
    drawEyeShape(i ? 40 : 88, 32, e);
  }
  if (emo == SLEEPY && faceDemo < 0) {
    display.setTextSize(1); display.setTextColor(SSD1306_WHITE); display.setCursor(OLED_W - 12, 2);
    display.print((frame % 20) < 10 ? "z" : "Z");
  }
  display.display();
}

// ============================ I2C / IMU =====================================
bool i2cProbe(uint8_t a) { Wire.beginTransmission(a); return Wire.endTransmission() == 0; }

bool readRegs(uint8_t dev, uint8_t reg, uint8_t *out, int n) {
  Wire.beginTransmission(dev);
  Wire.write(reg);
  if (Wire.endTransmission(false) != 0) return false;
  if (Wire.requestFrom((int)dev, n) != n) return false;
  for (int i = 0; i < n; i++) out[i] = Wire.read();
  return true;
}

void initI2CDevices() {
  oledAddr = i2cProbe(0x3C) ? 0x3C : i2cProbe(0x3D) ? 0x3D : 0;
  oledOK = oledAddr && display.begin(SSD1306_SWITCHCAPVCC, oledAddr);
  tofOK = i2cProbe(0x29) && tof.init();
  if (tofOK) { tof.setTimeout(60); tof.startContinuous(); } else tofMm = 9999;
  mpuAddr = i2cProbe(0x68) ? 0x68 : i2cProbe(0x69) ? 0x69 : 0;
  imuOK = false;
  if (mpuAddr) {   // MPU6050 and MPU6500 clones share these registers
    Wire.beginTransmission(mpuAddr);
    Wire.write(0x6B); Wire.write(0);
    imuOK = Wire.endTransmission() == 0;
    Wire.beginTransmission(mpuAddr); Wire.write(0x1B); Wire.write(0x10); Wire.endTransmission();   // gyro +-1000 dps
    Wire.beginTransmission(mpuAddr); Wire.write(0x1C); Wire.write(0x08); Wire.endTransmission();   // accel +-4 g
  }
}

void readIMU(uint32_t now, uint32_t &tiltSince) {
  if (!imuOK) return;
  uint8_t b[14];
  if (!readRegs(mpuAddr, 0x3B, b, 14)) return;
  int16_t v[7];
  for (int i = 0; i < 7; i++) v[i] = (int16_t)((b[2 * i] << 8) | b[2 * i + 1]);
  float ax = v[0] / ACC_LSB, ay = v[1] / ACC_LSB, az = v[2] / ACC_LSB;
  float gx = v[4] / GYRO_LSB, gy = v[5] / GYRO_LSB, gz = v[6] / GYRO_LSB;
  gyroZ = gz; accZ = az;
  float a = sqrtf(ax * ax + ay * ay + az * az);
  float g = sqrtf(gx * gx + gy * gy + (driving ? 0 : gz * gz));   // own turning isn't being shaken
  static uint8_t lowG = 0;
  lowG = a < FREEFALL_G ? lowG + 1 : 0;
  if (lowG == 2) { lastFallMs = now; Serial1.print("M 0 0\n"); }   // stop at once, from this core
  float jolt = fabsf(a - 1.0f);
  if (jolt > SHAKE_G || g > SHAKE_DPS) lastShakeMs = now;
  else if (driving && jolt > BUMP_G) lastBumpMs = now;
  if (az < TILT_Z) { if (!tiltSince) tiltSince = now; } else tiltSince = 0;
  tilted = tiltSince && now - tiltSince > 1000;
}

// Core 0: owns I2C (OLED + IMU) and reads the touch sensor
void faceTask(void *) {
  uint32_t nextBlink = millis() + 3000, blinkUntil = 0, tiltSince = 0;
  int frame = 0;
  for (;;) {
    if (testing) { vTaskDelay(pdMS_TO_TICKS(50)); continue; }
    uint32_t now = millis();
    readIMU(now, tiltSince);
    if (tofOK && (tof.readReg(0x13) & 0x07)) {             // RESULT_INTERRUPT_STATUS: new range ready
      uint16_t d = tof.readRangeContinuousMillimeters();
      tofMm = (tof.timeoutOccurred() || d >= 2000) ? 9999 : d;
    }
    if (digitalRead(TOUCH_PIN) == HIGH) lastPetMs = now;
    if ((int32_t)(now - nextBlink) > 0) { blinkUntil = now + 140; nextBlink = now + 2500 + esp_random() % 4000; }
    float blink = 0;
    if (now < blinkUntil) { uint32_t into = 140 - (blinkUntil - now); blink = into < 40 ? into / 40.0f : into < 100 ? 1 : (140 - into) / 40.0f; }
    // where the eyes want to look: think beat > searching for a lost person > what it sees > idle glances
    static float glance = 0, lookS = 0; static uint32_t glanceAt = 0;
    float target;
    if ((int32_t)(thinkUntil - now) > 0) target = (int32_t)(thinkAltUntil - now) > 0 ? thinkAlt : thinkLook;   // weighs options, looks where it will go
    else if (!personSeen && personLostMs && now - personLostMs < 3000) {                                     // where did you go?
      float k = (now - personLostMs) / 1000.0f;
      target = k < 1 ? lastSeenSide * 0.9f : k < 2 ? -lastSeenSide * 0.4f : lastSeenSide * 0.6f;
    } else if (personSeen || motionSeen) target = lookX;
    else {
      if ((int32_t)(now - glanceAt) > 0) { glance = esp_random() % 100 < 30 ? 0 : ((esp_random() % 1000) / 500.0f - 1) * 0.6f; glanceAt = now + 2500 + esp_random() % 3500; }
      target = glance;
    }
    lookS += (target - lookS) * 0.35f;                        // eyes glide (~100 ms), no jumps
    if (oledOK) drawFace(emotion, lookS, blink, frame++);
    // the arm moves with its feelings (sleeping: down)
    bool petNow = lastPetMs && now - lastPetMs < 1500, showOff = lastExpressMs && now - lastExpressMs < 1200;
    int a = sleeping ? 0 : armAngle(emotion, now / 1000.0f, petNow, showOff, (now - emoSince) / 1000.0f);
    arm(a / 3 * 3);                                          // 3-degree steps: fewer messages
    vTaskDelay(pdMS_TO_TICKS(40));
  }
}

// ============================ EARS ==========================================
void earTask(void *) {
  static int32_t buf[256];
  float floorLvl = 0;
  bool wasLoud = false;
  uint32_t lastClapMs = 0;
  for (;;) {
    if (testing) { vTaskDelay(pdMS_TO_TICKS(20)); continue; }   // the self-test reads the mic itself
    size_t n = mic.readBytes((char *)buf, sizeof(buf)) / 4;
    if (!n) { vTaskDelay(pdMS_TO_TICKS(10)); continue; }
    double sum = 0, sum2 = 0;
    for (size_t i = 0; i < n; i++) { float s = (float)(buf[i] >> 14); sum += s; sum2 += s * s; }
    double mean = sum / n;
    float level = sqrtf(fmax(0.0, sum2 / n - mean * mean));
    micLevel = level;
    uint32_t now = millis();
    if (now < muteUntil || testing) { wasLoud = false; continue; }
    if (floorLvl == 0) floorLvl = level;
    if (level < floorLvl * 2) floorLvl = floorLvl * 0.995f + level * 0.005f;
    noiseFloor = floorLvl;
    bool loud = level > floorLvl * LOUD_X;
    if (loud && !wasLoud) {                 // start of a clap / bang
      if (now - lastClapMs > 150 && now - lastClapMs < 700) lastClap2Ms = now;
      lastClapMs = now;
      lastLoudMs = now;
    } else if (!loud && level > floorLvl * VOICE_X) lastVoiceMs = now;
    wasLoud = loud;
  }
}

// ============================ CAMERA ========================================
#define VW 80
#define VH 60
uint8_t grayA[VW * VH];

bool initCamera() {
  camera_config_t c = {};
  c.ledc_channel = LEDC_CHANNEL_0;  c.ledc_timer = LEDC_TIMER_0;
  c.pin_d0 = Y2_GPIO_NUM; c.pin_d1 = Y3_GPIO_NUM; c.pin_d2 = Y4_GPIO_NUM; c.pin_d3 = Y5_GPIO_NUM;
  c.pin_d4 = Y6_GPIO_NUM; c.pin_d5 = Y7_GPIO_NUM; c.pin_d6 = Y8_GPIO_NUM; c.pin_d7 = Y9_GPIO_NUM;
  c.pin_xclk = XCLK_GPIO_NUM; c.pin_pclk = PCLK_GPIO_NUM;
  c.pin_vsync = VSYNC_GPIO_NUM; c.pin_href = HREF_GPIO_NUM;
  c.pin_sccb_sda = SIOD_GPIO_NUM; c.pin_sccb_scl = SIOC_GPIO_NUM;
  c.pin_pwdn = -1; c.pin_reset = -1;
  c.xclk_freq_hz = 20000000;
  c.pixel_format = PIXFORMAT_RGB565;
  c.frame_size = FRAMESIZE_QQVGA;
  c.fb_count = 2;
  c.fb_location = CAMERA_FB_IN_PSRAM;
  c.grab_mode = CAMERA_GRAB_LATEST;
  if (esp_camera_init(&c) != ESP_OK) return false;
  sensor_t *s = esp_camera_sensor_get();
  s->set_vflip(s, 1);
  return true;
}

inline void pixel(camera_fb_t *fb, int x, int y, int &r, int &g, int &b) {
  int i = (y * fb->width + x) * 2;
  uint16_t p = (fb->buf[i] << 8) | fb->buf[i + 1];
  r = ((p >> 11) & 0x1F) << 3;
  g = ((p >> 5) & 0x3F) << 2;
  b = (p & 0x1F) << 3;
}

camera_fb_t *freshFrame() {
  camera_fb_t *fb = esp_camera_fb_get();
  if (fb) esp_camera_fb_return(fb);
  return esp_camera_fb_get();
}

// shortcut: skin colour is a rough people finder (wood/brown walls can fool it);
// upgrade to Espressif's ESP-WHO face detection if false alarms are a problem.
Vision see() {
  Vision v = {false, 0.5f, 0, false, 0.5f, tofMm};
  if (!camOK) return v;
  camera_fb_t *fb = freshFrame();
  if (!fb) return v;
  int sx = fb->width / VW, sy = fb->height / VH;
  for (int y = 0; y < VH; y++)
    for (int x = 0; x < VW; x++) {
      int r, g, b; pixel(fb, x * sx, y * sy, r, g, b);
      grayA[y * VW + x] = (77 * r + 150 * g + 29 * b) >> 8;
    }
  esp_camera_fb_return(fb);
  delay(80);
  fb = freshFrame();
  if (!fb) return v;
  uint32_t skin = 0, moved = 0; uint64_t skinX = 0, moveX = 0;
  for (int y = 0; y < VH; y++)
    for (int x = 0; x < VW; x++) {
      int r, g, b; pixel(fb, x * sx, y * sy, r, g, b);
      int Y  = (77 * r + 150 * g + 29 * b) >> 8;
      int Cb = 128 + (-43 * r - 85 * g + 128 * b) / 256;
      int Cr = 128 + (128 * r - 107 * g - 21 * b) / 256;
      if (Y > 50 && Cb >= 77 && Cb <= 127 && Cr >= 135 && Cr <= 173) { skin++; skinX += x; }
      if (abs(Y - grayA[y * VW + x]) > 25) { moved++; moveX += x; }
    }
  esp_camera_fb_return(fb);
  v.dist = tofMm;
  const float N = VW * VH;
  v.pfrac = skin / N;
  if (v.pfrac >= MIN_PERSON) { v.person = true; v.px = (float)skinX / skin / VW; }
  if (moved / N >= MIN_MOTION) { v.motion = true; v.mx = (float)moveX / moved / VW; }
  return v;
}

// ============================ LEARNING ======================================
int moodBucket() { return valence < -0.2f ? 0 : valence > 0.3f ? 2 : 1; }

int toState(const Vision &v, bool heard) {
  int pos;
  if (!v.person) pos = lastSeenSide < 0 ? 0 : 1;
  else pos = 2 + constrain((int)(v.px * 3), 0, 2) * 2 + (v.pfrac >= NEAR_FRAC ? 1 : 0);
  return pos + (heard ? 8 : 0) + 16 * moodBucket();
}

int bestAction(int s, bool noShow = false) {
  int best = 0;
  for (int a = 1; a < N_ACTIONS; a++) if (!(noShow && a == A_EXPRESS) && Q[s][a] > Q[s][best]) best = a;
  return best;
}

// Showing off (EXPRESS) at most once per EXPRESS_COOL, like a desk robot's occasional celebrations
int chooseAction(int s) {
  float eps = emotion == BORED ? max(epsilon, EPS_BORED) : epsilon;
  bool noShow = lastExpressMs && millis() - lastExpressMs < EXPRESS_COOL;
  lastRandom = (float)esp_random() / 4294967295.0f < eps;
  if (lastRandom) return esp_random() % (noShow ? N_ACTIONS - 1 : N_ACTIONS);
  return bestAction(s, noShow);
}

float dirOf(int a) { return a == A_LEFT ? -0.7f : a == A_RIGHT ? 0.7f : 0; }
// Think beat: look where it is going before it goes; the closer the call, the longer it ponders,
// and on a close call the eyes first dart to the other option.
void think(int s, int a) {
  int b1 = bestAction(s), b2 = b1 == 0 ? 1 : 0;
  for (int i = 0; i < N_ACTIONS; i++) if (i != b1 && Q[s][i] > Q[s][b2]) b2 = i;
  float gap = Q[s][b1] - Q[s][b2];
  uint32_t ms = lastRandom ? 500 : 200 + (uint32_t)(700 * (1 - min(1.0f, gap / 0.5f)));
  thinkLook = dirOf(a);
  if (!lastRandom && gap < 0.15f && b2 != a) { thinkAlt = dirOf(b2); thinkAltUntil = millis() + ms / 3; } else thinkAltUntil = millis();
  thinkUntil = millis() + ms;
  delay(ms);
}

void learn(int s, int a, float r, int s2) {
  Q[s][a] += ALPHA * (r + GAMMA * Q[s2][bestAction(s2)] - Q[s][a]);
}

void resetQ() {
  memset(Q, 0, sizeof(Q));
  memset(visits, 0, sizeof(visits));
  epsilon = EPS_START;
  stepCount = dreamCount = 0;
}

void printQ() {
  const char *pos[8] = {"lost(L)", "lost(R)", "left/far", "left/near",
                        "centre/far", "centre/near", "right/far", "right/near"};
  const char *mood[3] = {"sad", "ok", "happy"};
  Serial.println("state                       FWD   BACK   LEFT  RIGHT   WAIT  EXPR  best");
  for (int s = 0; s < N_STATES; s++) {
    Serial.printf("%-12s%-7s%-6s", pos[s % 8], (s % 16) >= 8 ? "+heard" : "", mood[s / 16]);
    for (int a = 0; a < N_ACTIONS; a++) Serial.printf("%7.2f", Q[s][a]);
    Serial.printf("  %s\n", ACTION_NAMES[bestAction(s)]);
  }
  Serial.printf("steps=%lu dreams=%lu eps=%.3f valence=%.2f energy=%.2f\n",
                (unsigned long)stepCount, (unsigned long)dreamCount, epsilon, valence, energy);
}

// ============================ MOOD ==========================================
// Feelings fade back toward calm, so happiness never sticks at the top and every good or bad
// event can still change it (that change is the reward it learns from).
void relax() { valence -= valence * 0.04f; anger *= 0.92f; }

void updateMood(const Vision &v, bool pet, bool shake, bool loud, bool voice, bool clap2, bool bump, bool peek, bool greet) {
  bool stim = v.person || v.motion || pet || voice || loud || clap2;
  if (v.person) { valence += 0.012f; energy += 0.006f; }
  if (v.motion)   energy += 0.006f;
  if (voice)    { valence += 0.02f; energy += 0.01f; }
  if (pet)      { valence += 0.30f; energy += 0.10f; }
  if (loud)     { valence -= 0.05f; energy += 0.15f; }
  if (clap2)    { valence += 0.10f; energy += 0.25f; }
  if (peek)     { valence += 0.15f; energy += 0.10f; }
  if (greet)    { valence += 0.15f; energy += 0.10f; }
  if (shake)    { valence -= 0.25f; energy += 0.10f; anger += 1.5f; }
  if (bump)     { valence -= 0.08f; anger += 1.0f; }
  if (stim) lonelySteps = 0; else { lonelySteps++; valence -= 0.004f; }
  energy -= 0.004f;
  valence = constrain(valence, -1.0f, 1.0f);
  energy  = constrain(energy, 0.0f, 1.0f);
  if (energy < 0.08f && lonelySteps > 60) sleeping = true;
}

// Strongest feeling wins (same order as pickEmotion() in the simulator)
int pickEmotion(const Vision &v) {
  uint32_t t = millis();
  auto within = [&](uint32_t at, uint32_t ms) { return at && t - at < ms; };
  if (tilted || within(lastFallMs, 4000)) return SCARED;
  if (cliffBits || within(lastCliffMs, 2000)) return WORRIED;
  if (anger > 2.5f && (within(lastShakeMs, 4000) || within(lastBumpMs, 4000))) return ANGRY;
  if (within(lastShakeMs, 2500)) return DIZZY;
  if (within(lastPeekMs, 2500) || within(lastClap2Ms, 2500)) return EXCITED;   // excited only by real events
  if (within(lastGreetMs, 2500)) return AWE;
  if (within(lastAnnoyedMs, 2500)) return ANNOYED;
  if (within(lastLoudMs, 2000)) return STARTLED;
  if (sleeping) return SLEEPY;
  if (within(lastBumpMs, 2000)) return FRUSTRATED;
  if (v.person && v.pfrac > TOO_CLOSE) return SQUINT;
  if (valence > 0.45f || (emotion == HAPPY && valence > 0.30f)) return HAPPY;     // hysteresis: no flicker
  if (valence < -0.35f || (emotion == SAD && valence < -0.20f)) return SAD;
  if (lonelySteps > 30) return BORED;
  if (v.person && fabsf(v.px - 0.5f) < 0.17f) return FOCUSED;
  if (v.person) return CURIOUS;
  if (v.motion) return SUSPICIOUS;
  return NEUTRAL;
}

// ============================ ACTIONS =======================================
void doAction(int a) {
  switch (a) {
    case A_FORWARD: drive(DRIVE_SPEED, DRIVE_SPEED);   delay(ACTION_MS); break;
    case A_BACK:    drive(-DRIVE_SPEED, -DRIVE_SPEED); delay(ACTION_MS); break;
    case A_LEFT:    drive(-TURN_SPEED, TURN_SPEED);    delay(ACTION_MS); break;
    case A_RIGHT:   drive(TURN_SPEED, -TURN_SPEED);    delay(ACTION_MS); break;
    case A_WAIT:    delay(ACTION_MS); break;
    case A_EXPRESS:
      lastExpressMs = millis();                       // the face task waves the arm
      drive(TURN_SPEED * 7 / 10, -TURN_SPEED * 7 / 10); delay(200);
      drive(-TURN_SPEED * 7 / 10, TURN_SPEED * 7 / 10); delay(200);
      drive(0, 0);
      if (esp_random() % 2 && sayBudget(4000)) babble(V_SHOWOFF);
      break;
  }
  drive(0, 0);
  delay(300);      // look and listen before judging what happened (and lets the eyes settle)
}

// ============================ SD CARD =======================================
#define BRAIN_FILE "/nibbo/brain3.bin"
#define MEM_FILE   "/nibbo/memories3.bin"
#define LOG_FILE   "/nibbo/log3.csv"
const uint32_t BRAIN_MAGIC = 0xC0230003;   // bump if you change states/actions
struct BrainHeader { uint32_t magic, nStates, nActions, steps, dreams; float eps; };

#define BRAIN_TMP  BRAIN_FILE ".tmp"
File memF, logF;   // kept open: re-opening a big file to append walks its whole FAT chain

void flushFiles() { if (memF) memF.flush(); if (logF) logF.flush(); }
void closeFiles() { if (memF) memF.close(); if (logF) logF.close(); }

// Write to a temp file, then swap it in, so a power cut never leaves a half-written brain.
bool saveBrain() {
  if (!sdOK) return false;
  flushFiles();
  File f = SD_MMC.open(BRAIN_TMP, FILE_WRITE);
  if (!f) return false;
  BrainHeader h = {BRAIN_MAGIC, N_STATES, N_ACTIONS, stepCount, dreamCount, epsilon};
  size_t want = sizeof(h) + sizeof(Q) + sizeof(visits);
  size_t n = f.write((uint8_t *)&h, sizeof(h)) + f.write((uint8_t *)Q, sizeof(Q)) +
             f.write((uint8_t *)visits, sizeof(visits));
  f.close();
  if (n != want) { SD_MMC.remove(BRAIN_TMP); return false; }   // card full: keep the old brain
  SD_MMC.remove(BRAIN_FILE);
  return SD_MMC.rename(BRAIN_TMP, BRAIN_FILE);
}

bool loadBrainFrom(const char *path) {
  if (!SD_MMC.exists(path)) return false;
  File f = SD_MMC.open(path, FILE_READ);
  if (!f) return false;
  BrainHeader h;
  bool ok = f.read((uint8_t *)&h, sizeof(h)) == sizeof(h) && h.magic == BRAIN_MAGIC &&
            h.nStates == N_STATES && h.nActions == N_ACTIONS &&
            f.read((uint8_t *)Q, sizeof(Q)) == sizeof(Q) &&
            f.read((uint8_t *)visits, sizeof(visits)) == sizeof(visits);
  f.close();
  if (ok) { stepCount = h.steps; dreamCount = h.dreams; epsilon = h.eps; } else resetQ();
  return ok;
}

// A power cut between remove and rename leaves only the temp file, so try that too.
bool loadBrain() {
  if (!sdOK) return false;
  if (loadBrainFrom(BRAIN_FILE)) return true;
  if (loadBrainFrom(BRAIN_TMP)) { SD_MMC.rename(BRAIN_TMP, BRAIN_FILE); return true; }
  return false;
}

void remember(int s, int a, float r, int s2) {
  if (!sdOK) return;
  if (!memF) memF = SD_MMC.open(MEM_FILE, FILE_APPEND);
  if (!memF) return;
  Memory m = {(uint8_t)s, (uint8_t)a, (uint8_t)s2, 0, r};
  memF.write((uint8_t *)&m, sizeof(m));
}

// Replay random past experiences while asleep ("dreaming")
void dream() {
  closeFiles();   // reopened on the next awake step
  if (!sdOK || !SD_MMC.exists(MEM_FILE)) return;
  File f = SD_MMC.open(MEM_FILE, FILE_READ);
  if (!f) return;
  uint32_t count = f.size() / sizeof(Memory);
  if (count >= 50) {
    for (int i = 0; i < DREAM_BATCH; i++) {
      Memory m;
      f.seek((esp_random() % count) * sizeof(Memory));
      if (f.read((uint8_t *)&m, sizeof(m)) != sizeof(m)) break;
      if (m.s < N_STATES && m.a < N_ACTIONS && m.s2 < N_STATES) { learn(m.s, m.a, m.r, m.s2); dreamCount++; }
    }
  }
  f.close();
}

void logStep(int s, int a, float r, int s2) {
  if (!sdOK) return;
  if (!logF) logF = SD_MMC.open(LOG_FILE, FILE_APPEND);
  if (!logF) return;
  logF.printf("%lu,%lu,%d,%s,%.3f,%d,%s,%.2f,%.2f,%.3f\n", (unsigned long)millis(),
           (unsigned long)stepCount, s, ACTION_NAMES[a], r, s2, EMO_NAMES[emotion],
           valence, energy, epsilon);
}

bool initSD() {
  SD_MMC.setPins(SD_CLK, SD_CMD, SD_D0);
  if (!SD_MMC.begin("/sdcard", true)) return false;
  if (!SD_MMC.exists("/nibbo")) SD_MMC.mkdir("/nibbo");
  if (!SD_MMC.exists(LOG_FILE)) {
    File f = SD_MMC.open(LOG_FILE, FILE_WRITE);
    if (f) { f.println("ms,step,state,action,reward,next_state,emotion,valence,energy,epsilon"); f.close(); }
  }
  return true;
}

// ============================ SELF-TEST =====================================
// Lines "@T <id> <PASS|FAIL|WARN|ASK|WAIT|INFO> <message>" are read by the web app.
void report(const char *id, const char *status, const char *fmt, ...) {
  char msg[220];
  va_list ap; va_start(ap, fmt); vsnprintf(msg, sizeof(msg), fmt, ap); va_end(ap);
  Serial.printf("@T %s %s %s\n", id, status, msg);
}

int i2cScan(int sda, int scl) {
  Wire.end();
  Wire.begin(sda, scl, 100000);
  int n = 0;
  for (uint8_t a = 1; a < 127; a++) if (i2cProbe(a)) n++;
  return n;
}

float spinDegrees(int l, int r, int ms) {   // turn measured by the gyro, + = left
  float bias = 0;
  for (int i = 0; i < 20; i++) { uint8_t b[2]; readRegs(mpuAddr, 0x47, b, 2); bias += (int16_t)((b[0] << 8) | b[1]) / GYRO_LSB; delay(10); }
  bias /= 20;
  float deg = 0;
  uint32_t t0 = millis(), last = t0;
  drive(l, r);
  while (millis() - t0 < (uint32_t)ms + 300) {          // +300 ms to coast to a stop
    if (millis() - t0 >= (uint32_t)ms) drive(0, 0);
    uint8_t b[2];
    if (readRegs(mpuAddr, 0x47, b, 2)) {
      uint32_t now = millis();
      deg += ((int16_t)((b[0] << 8) | b[1]) / GYRO_LSB - bias) * (now - last) / 1000.f;
      last = now;
    }
    delay(5);
  }
  drive(0, 0);
  return deg;
}

void selfTest() {
  testing = true;
  drive(0, 0);
  delay(150);
  Serial.println("@T start");
  report("fw", "INFO", "%s", FW_VERSION);

  // --- Board
  if (psramFound()) report("psram", "PASS", "%u MB PSRAM", (unsigned)(ESP.getPsramSize() >> 20));
  else report("psram", "FAIL", "No PSRAM. In Arduino IDE set Tools > PSRAM > OPI PSRAM and re-flash.");

  // --- Camera
  if (camOK) {
    camera_fb_t *fb = freshFrame();
    if (fb) { report("camera", "PASS", "Picture %dx%d OK", fb->width, fb->height); esp_camera_fb_return(fb); }
    else report("camera", "FAIL", "Camera started but gives no picture. Re-seat the ribbon cable.");
  } else report("camera", "FAIL", "Camera not found. Open the connector latch, push the ribbon fully in (contacts toward the board), close it.");

  // --- SD card
  if (sdOK) report("sd", "PASS", "%llu MB card", SD_MMC.cardSize() >> 20);
  else report("sd", "FAIL", "No SD card. Insert it, format FAT32 (cards over 32 GB: use a FAT32 formatter), retry.");

  // --- I2C: OLED + IMU, and detect swapped SDA/SCL
  int normal = i2cScan(I2C_SDA, I2C_SCL);
  int swapped = normal ? 0 : i2cScan(I2C_SCL, I2C_SDA);
  Wire.end();
  Wire.begin(I2C_SDA, I2C_SCL, 400000);
  initI2CDevices();
  if (!normal && swapped)
    report("i2c", "FAIL", "SDA and SCL are SWAPPED. Swap the wires on GPIO41 and GPIO42 (OLED and MPU).");
  else if (!normal)
    report("i2c", "FAIL", "Nothing on the I2C bus. Check OLED/MPU VCC->3V3, GND, SDA->GPIO41, SCL->GPIO42.");
  else report("i2c", "PASS", "%d device(s) found", normal);

  if (oledOK) { report("oled", "PASS", "OLED at 0x%02X - look: eyes are showing", oledAddr); drawFace(HAPPY, 0, 0, 0); }
  else if (normal) report("oled", "FAIL", "OLED not found (MPU is). Check the OLED's own SDA/SCL/VCC/GND wires.");
  else report("oled", "FAIL", "OLED not found - fix the I2C problem first.");

  if (imuOK) {
    uint8_t who = 0; readRegs(mpuAddr, 0x75, &who, 1);
    const char *name = who == 0x68 ? "MPU6050" : who == 0x70 ? "MPU6500" : who == 0x71 ? "MPU9250" : "MPU clone";
    report("imu", "PASS", "%s (id 0x%02X) at 0x%02X", name, who, mpuAddr);
    uint8_t b[6]; float az = 1;
    if (readRegs(mpuAddr, 0x3B, b, 6)) az = (int16_t)((b[4] << 8) | b[5]) / ACC_LSB;
    if (az < -0.6f) report("imu_mount", "WARN", "MPU is upside down (z=%.2fg). Mount it chip-up, or tip-over detection will think it fell.", az);
    else if (az < 0.6f) report("imu_mount", "WARN", "MPU is tilted (z=%.2fg). Mount it flat on the robot.", az);
    else report("imu_mount", "PASS", "Mounted flat (z=%.2fg)", az);
  } else if (normal) report("imu", "FAIL", "MPU not found (OLED is). Check the MPU's SDA/SCL/VCC/GND wires.");
  else report("imu", "FAIL", "MPU not found - fix the I2C problem first.");

  // --- Obstacle sensor (optional part)
  if (!tofOK) report("tof", "WARN", "No VL53L0X obstacle sensor (0x29). Optional: without it the robot only feels bumps. Check VIN->3V3, GND, SDA->41, SCL->42.");
  else {
    report("tof", "WAIT", "Hold your hand about 10 cm in front of the robot (8 s)...");
    uint32_t t0 = millis(); int best = 9999;
    while (millis() - t0 < 8000) {
      uint16_t d = tof.readRangeContinuousMillimeters();
      if (!tof.timeoutOccurred() && d < 2000 && abs((int)d - 100) < abs(best - 100)) best = d;
      if (best > 50 && best < 180) break;
      delay(30);
    }
    if (best > 50 && best < 180) report("tof", "PASS", "Saw your hand at %d cm", best / 10);
    else if (best < 2000) report("tof", "WARN", "Saw something at %d cm, not your hand. Is it facing forward and not covered (protective film still on)?", best / 10);
    else report("tof", "FAIL", "Sensor answers but sees nothing. Peel off the protective film and point it forward.");
  }

  // --- Microphone
  {
    static int32_t buf[512];
    delay(100);
    size_t n = mic.readBytes((char *)buf, sizeof(buf)) / 4;
    bool allZero = true, allSame = true;
    for (size_t i = 0; i < n; i++) { if (buf[i]) allZero = false; if (buf[i] != buf[0]) allSame = false; }
    if (!n) report("mic", "FAIL", "No data from mic. Check SCK->GPIO1, WS->GPIO2.");
    else if (allZero) report("mic", "FAIL", "Mic sends only zeros. Check SD->GPIO3, VDD->3V3, GND, and L/R->GND.");
    else if (allSame) report("mic", "FAIL", "Mic data is stuck. SCK (GPIO1) and WS (GPIO2) may be swapped.");
    else report("mic", "PASS", "Mic hears (level %.0f)", micLevel);
  }

  // --- Speaker (only a human can confirm)
  chirp(600, 600, 150); delay(100); chirp(900, 900, 150); delay(100); chirp(1200, 1200, 150);
  report("speaker", "ASK", "Did you hear 3 rising beeps?");

  // --- Touch
  if (digitalRead(TOUCH_PIN) == HIGH)
    report("touch", "FAIL", "Touch reads ON without touching. Check OUT->GPIO14, or the TTP223 is set to toggle/active-low mode (pads A/B).");
  else {
    report("touch", "WAIT", "Touch the TTP223 sensor now (10 s)...");
    uint32_t t0 = millis(); bool got = false;
    while (millis() - t0 < 10000) { if (digitalRead(TOUCH_PIN) == HIGH) { got = true; break; } delay(20); }
    if (got) report("touch", "PASS", "Touch felt"); else report("touch", "FAIL", "No touch felt. Check OUT->GPIO14, VCC->3V3, GND.");
  }

  // --- Motor board link
  while (Serial1.available()) Serial1.read();
  linkLine = "";
  Serial1.print("P\n");
  String reply, l;
  for (uint32_t t0 = millis(); millis() - t0 < 500;) {     // skip "B ..." battery lines
    if (readLink(l)) { reply = l; if (l.startsWith("PONG")) break; }
    delay(2);
  }
  bool link = reply.startsWith("PONG");
  if (link && reply.length() <= 5) report("link", "WARN", "Super mini answers, but runs old code (no arm or battery). Flash nibbo-motors 5.1.");
  else if (link) report("link", "PASS", "Super mini answers");
  else if (reply.length()) report("link", "FAIL", "Super mini sends garbage ('%s'). Re-flash it with nibbo_motors.", reply.c_str());
  else report("link", "FAIL", "Super mini silent. Check S3 GPIO21->mini GPIO20, mini GPIO21->S3 GPIO19, common GND, mini powered and flashed.");

  // --- Battery (measured by the super mini)
  if (link) {
    int mv = reply.length() > 5 ? reply.substring(5).toInt() : 0;
    if (mv) batMv = mv;
    if (mv < 1000) report("battery", "WARN", "No battery reading. Add the two 100k resistors: battery+ -> 100k -> mini GPIO3 -> 100k -> GND.");
    else if (mv > 4350) report("battery", "FAIL", "Battery reads %.2f V - too high for a lithium cell. Check the resistors are both 100k and the charger is set to 4.2 V.", mv / 1000.0f);
    else if (mv < BAT_EMPTY_MV) report("battery", "WARN", "Battery %.2f V - nearly empty, charge it before the motor test.", mv / 1000.0f);
    else report("battery", "PASS", "Battery %.2f V", mv / 1000.0f);

    // --- Cliff sensors
    int sp = reply.indexOf(' ', 5);
    if (sp < 0) report("cliff", "WARN", "Wheel board runs old code without cliff sensors. Flash nibbo-motors 5.1.");
    else {
      int bits = reply.substring(sp + 1).toInt();
      if (bits == 3) report("cliff", "FAIL", "Both cliff sensors say 'no floor' while it stands on the floor. Check DO->mini GPIO0/GPIO1, VCC->3V3, GND, and that they point down about 5 mm above the floor. Very dark or shiny floors can also do this: turn the blue screw on each module.");
      else if (bits) report("cliff", "FAIL", "The %s cliff sensor says 'no floor' on the floor. Check its wires and height, or turn its blue screw until its second LED lights on the floor.", bits == 1 ? "LEFT (GPIO0)" : "RIGHT (GPIO1)");
      else {
        report("cliff", "WAIT", "Lift the robot's FRONT off the floor (10 s)...");
        int seen = 0;
        for (uint32_t t1 = millis(); millis() - t1 < 10000 && seen != 3;) {
          String l2; if (readLink(l2) && l2.startsWith("C ")) seen |= l2.substring(2).toInt();
          delay(5);
        }
        if (seen == 3) report("cliff", "PASS", "Both cliff sensors saw the edge");
        else if (seen) report("cliff", "FAIL", "Only the %s cliff sensor reacted. Check the other one's DO wire, or turn its blue screw.", seen == 1 ? "LEFT" : "RIGHT");
        else report("cliff", "FAIL", "Neither cliff sensor reacted when lifted. Check DO->mini GPIO0/GPIO1 and turn the blue screws.");
      }
    }

    // --- Arm servo (only a human can confirm)
    armDeg = -1; arm(0); delay(500); arm(110); delay(700); arm(0); delay(600); arm(30);
    report("arm", "ASK", "Did the arm go DOWN, UP, then DOWN again?");
  }

  // --- Motors, measured with the gyro
  if (!link) report("motors", "FAIL", "Skipped: fix the super mini link first.");
  else if (!imuOK) {
    drive(-TURN_SPEED, TURN_SPEED); delay(500); drive(0, 0); delay(300);
    drive(DRIVE_SPEED, DRIVE_SPEED); delay(400); drive(0, 0);
    report("motors", "ASK", "No MPU to measure. Did it turn LEFT, then drive FORWARD?");
  } else {
    report("motors", "WAIT", "Lift nothing - robot will spin left, then drive forward...");
    float sign = accZ < 0 ? -1 : 1;
    float spin = sign * spinDegrees(-TURN_SPEED, TURN_SPEED, 500);
    delay(300);
    float fwd = sign * spinDegrees(DRIVE_SPEED, DRIVE_SPEED, 400);
    drive(-DRIVE_SPEED, -DRIVE_SPEED); delay(400); drive(0, 0);   // come back
    report("motors", "INFO", "spin=%.0f deg, forward drift=%.0f deg", spin, fwd);
    if (fabsf(spin) < 8 && fabsf(fwd) < 8)
      report("motors", "FAIL", "Motors don't move. Check: battery on, TB6612 VM->battery+, VCC->3V3, STBY+PWMA+PWMB->3V3, AIN1/2->mini 4/5, BIN1/2->mini 6/7.");
    else if (fabsf(fwd) >= 15 && fabsf(spin) < 15)
      report("motors", "FAIL", "%s motor runs backwards. Swap that motor's two wires (or set INVERT_%s true in nibbo_motors).",
             fwd > 0 ? "LEFT" : "RIGHT", fwd > 0 ? "LEFT" : "RIGHT");
    else if (spin <= -15)
      report("motors", "WARN", "Turns the wrong way. Did it drive BACKWARD? Then swap both motors' wires. If it went forward, swap the left and right motor plugs (AO<->BO).");
    else if (fabsf(fwd) >= 15)
      report("motors", "WARN", "Drifts %.0f deg when driving straight - one motor is weaker. Fine to continue.", fwd);
    else report("motors", "PASS", "Turns left and drives straight");
  }

  Serial.println("@T done");
  testing = false;
}

// ============================ SERIAL ========================================
void handleSerial() {
  while (Serial.available()) {
    switch (Serial.read()) {
      case 't': selfTest(); break;
      case 'r': resetQ(); valence = 0; energy = 0.6f; anger = 0; closeFiles(); saveBrain(); if (sdOK) SD_MMC.remove(MEM_FILE); Serial.println("Brain reset."); break;
      case 'p': paused = !paused; drive(0, 0); Serial.println(paused ? "Paused" : "Running"); break;
      case 's': Serial.println(saveBrain() ? "Saved" : "Save failed"); break;
      case 'q': printQ(); break;
      case 'e': epsilon = 0; Serial.println("Exploit mode"); break;
      case 'm': Serial.printf("mic level=%.0f background=%.0f\n", micLevel, noiseFloor); break;
      case 'f':                                                 // face demo: every expression for 1.5 s
        paused = true; drive(0, 0);
        for (int k = 0; k < N_EXPR; k++) { faceDemo = k; Serial.printf("face: %s\n", EXPRS[k].name); delay(1500); }
        faceDemo = -1; paused = false; Serial.println("Running"); break;
      case 'i': Serial.printf("@I %s cam=%d sd=%d oled=%d imu=%d tof=%d bat=%d steps=%lu\n", FW_VERSION, camOK, sdOK, oledOK, imuOK, tofOK, batMv, (unsigned long)stepCount); break;
    }
  }
}

// ============================ MAIN ==========================================
Vision prevView;

void setup() {
  Serial.begin(115200);
  Serial1.begin(115200, SERIAL_8N1, MOTOR_RX, MOTOR_TX);
  delay(300);
  Serial.printf("\n=== %s ===\n", FW_VERSION);
  drive(0, 0);
  pinMode(TOUCH_PIN, INPUT);

  Wire.begin(I2C_SDA, I2C_SCL, 400000);
  initI2CDevices();

  mic.setPins(MIC_SCK, MIC_WS, -1, MIC_SD);
  mic.begin(I2S_MODE_STD, 16000, I2S_DATA_BIT_WIDTH_32BIT, I2S_SLOT_MODE_MONO, I2S_STD_SLOT_LEFT);
  spk.setPins(SPK_BCLK, SPK_LRC, SPK_DIN);
  spk.begin(I2S_MODE_STD, SPK_RATE, I2S_DATA_BIT_WIDTH_16BIT, I2S_SLOT_MODE_MONO);

  camOK = initCamera();
  if (!camOK) Serial.println("@W camera not found - running blind (no people or motion), check the ribbon cable");
  sdOK = initSD();
  resetQ();
  loadBrain();
  Serial.printf("cam=%d sd=%d oled=%d imu=%d steps=%lu  (send 't' for a self-test)\n",
                camOK, sdOK, oledOK, imuOK, (unsigned long)stepCount);

  xTaskCreatePinnedToCore(faceTask, "face", 4096, nullptr, 1, nullptr, 0);
  xTaskCreatePinnedToCore(earTask,  "ears", 4096, nullptr, 1, nullptr, 0);

  arm(30);
  hello();
  prevView = see();
}

// Short status while it rests (sleeping / tipped over), so the Live view keeps up
void restStatus() {
  Serial.printf("@S {\"step\":%lu,\"a\":\"REST\",\"r\":0,\"emo\":\"%s\",\"val\":%.2f,\"en\":%.2f,\"eps\":%.3f,\"person\":0,"
                "\"motion\":0,\"pet\":0,\"heard\":0,\"bump\":0,\"peek\":0,\"dreams\":%lu,\"stop\":0,\"dist\":%u,\"arm\":%d,"
                "\"bat\":%d,\"cliff\":%d,\"fell\":0,\"anger\":%.1f}\n", (unsigned long)stepCount, EMO_NAMES[emotion], valence, energy,
                epsilon, (unsigned long)dreamCount, tofMm, armDeg, batMv, cliffBits, anger);
}

void loop() {
  handleSerial();
  pollLink();
  if (paused) { delay(50); return; }       // without a camera it still runs: hears, feels, avoids, sleeps
  uint32_t t0 = millis();

  // Reflexes come first
  if (tilted) { drive(0, 0); setEmotion(SCARED); restStatus(); delay(300); return; }
  if (batteryEmpty() && !sleeping) { drive(0, 0); sleeping = true; Serial.println("@B empty - charge me"); }
  if (sleeping) {
    setEmotion(SLEEPY);
    dream();                                  // learn from old memories
    energy += 0.01f;
    delay(500);
    bool wake = lastVoiceMs >= t0 || lastPetMs >= t0 || lastLoudMs >= t0 || lastShakeMs >= t0 || energy > 0.8f;
    if (wake && lastLoudMs >= t0 && lastClap2Ms < t0) lastAnnoyedMs = millis();   // woken by a bang (not a "come play" clap): grumpy
    restStatus();
    // after an empty battery, wait until it is properly charged before waking
    if (wake && !batteryLow()) { sleeping = false; lonelySteps = 0; energy = max(energy, 0.4f); saveBrain(); }
    return;
  }

  // 1. Where am I, how do I feel?
  bool heardBefore = millis() - lastVoiceMs < 3000 || millis() - lastClap2Ms < 3000;
  int s = toState(prevView, heardBefore);
  relax();
  float v0 = valence;

  // 2. Think + act
  int a = chooseAction(s);
  think(s, a);
  bool stopped = a == A_FORWARD && (tofMm < TOF_STOP_MM || cliffBits);   // reflex: never drive into what the laser sees
  doAction(stopped ? A_WAIT : a);
  pollLink();

  // 3. What happened?
  Vision now = see();
  pollLink();
  bool pet = lastPetMs >= t0, shake = lastShakeMs >= t0, bump = lastBumpMs >= t0;
  bool loud = lastLoudMs >= t0, clap2 = lastClap2Ms >= t0;
  bool cliff = lastCliffMs >= t0, fell = lastFallMs >= t0;
  if (cliff) { babble(V_EDGE); valence -= 0.10f; }
  if (fell)  { babble(V_FALL); valence -= 0.30f; }
  bool heard = millis() - lastVoiceMs < 3000 || millis() - lastClap2Ms < 3000;
  bool peek = now.person && !prevView.person && personLostMs && millis() - personLostMs < 3000;
  if (prevView.person && !now.person) personLostMs = millis();
  if (peek) { lastPeekMs = millis(); if (sayBudget(4000)) giggle(); }
  bool greet = now.person && !prevView.person && lonelySteps > 20;   // someone shows up after a lonely while
  if (greet) { lastGreetMs = millis(); if (sayBudget(4000)) hello(); }
  static uint32_t lastBumpSay = 0;
  if (bump && millis() - lastBumpSay > 5000 && sayBudget(4000)) { lastBumpSay = millis(); babble(V_BUMP); }
  if (now.person) lastSeenSide = now.px < 0.5f ? -1 : 1;
  else if (now.motion) lastSeenSide = now.mx < 0.5f ? -1 : 1;
  updateMood(now, pet, shake, loud, heard, clap2, bump, peek, greet);
  if (batteryLow()) energy = max(0.0f, energy - 0.01f);    // tires faster when the battery is low

  // 4. Reward
  float r = MOOD_REWARD * (valence - v0) + R_STEP + CURIOSITY / sqrtf(1.0f + visits[s][a]);
  if (visits[s][a] < 65535) visits[s][a]++;
  if (a == A_BACK) r += R_BACK;
  if (bump) r += R_BUMP;
  if (stopped) r += R_BLOCKED;
  if (cliff) r += R_CLIFF;
  if (fell) r += R_FALL;
  if (now.person) {
    bool facing = fabsf(now.px - 0.5f) < 0.17f;
    if (facing) r += R_FACING;
    if (facing && now.pfrac >= NEAR_FRAC) r += R_CLOSE_FACE;
    if (now.pfrac > TOO_CLOSE) r += R_TOO_CLOSE;
  } else if (prevView.person) r += R_LOST;

  // 5. Learn + remember
  int s2 = toState(now, heard);
  learn(s, a, r, s2);
  remember(s, a, r, s2);
  stepCount++;
  if (epsilon > EPS_MIN) epsilon *= EPS_DECAY;

  // 6. Show feelings
  personSeen = now.person; motionSeen = now.motion;
  lookX = now.person ? (now.px - 0.5f) * 2 : now.motion ? (now.mx - 0.5f) * 2 : lastSeenSide * 0.5f;
  // Reactions show at once; a mood changes only when wanted twice in a row and the current face
  // has been up for EMO_HOLD, so faces last seconds instead of flickering every step
  static int emoCand = NEUTRAL;
  int c = pickEmotion(now);
  if (c != emotion && (isReaction(c) || (c == emoCand && millis() - emoSince >= EMO_HOLD))) setEmotion(c);
  emoCand = c;

  // Status line for the web app
  Serial.printf("@S {\"step\":%lu,\"a\":\"%s\",\"r\":%.2f,\"emo\":\"%s\",\"val\":%.2f,\"en\":%.2f,"
                "\"eps\":%.3f,\"person\":%d,\"motion\":%d,\"pet\":%d,\"heard\":%d,\"bump\":%d,\"peek\":%d,\"dreams\":%lu,"
                "\"stop\":%d,\"dist\":%u,\"arm\":%d,\"bat\":%d,\"cliff\":%d,\"fell\":%d,\"anger\":%.1f}\n",
                (unsigned long)stepCount, ACTION_NAMES[a], r, EMO_NAMES[emotion], valence, energy, epsilon,
                now.person, now.motion, pet, heard, bump, peek, (unsigned long)dreamCount,
                stopped, now.dist, armDeg, batMv, cliff, fell, anger);
  logStep(s, a, r, s2);
  if (stepCount % SAVE_EVERY == 0) saveBrain();
  prevView = now;
}

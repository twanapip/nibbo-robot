<p align="center"><b>English</b> · <a href="translations/README.es.md">Español</a> · <a href="translations/README.pt.md">Português</a> · <a href="translations/README.fr.md">Français</a> · <a href="translations/README.de.md">Deutsch</a> · <a href="translations/README.it.md">Italiano</a> · <a href="translations/README.ru.md">Русский</a> · <a href="translations/README.tr.md">Türkçe</a> · <a href="translations/README.zh.md">中文</a> · <a href="translations/README.ja.md">日本語</a> · <a href="translations/README.ko.md">한국어</a> · <a href="translations/README.vi.md">Tiếng Việt</a> · <a href="translations/README.id.md">Bahasa Indonesia</a> · <a href="translations/README.hi.md">हिन्दी</a> · <a href="translations/README.bn.md">বাংলা</a> · <a href="translations/README.ar.md">العربية</a> · <a href="translations/README.ur.md">اردو</a></p>

<p align="center"><img src="media/logo.svg" alt="Nibbo logo" width="520"></p>

<p align="center"><b>A tiny desk robot with feelings, for about $50. It sees you, hears you, plays peek-a-boo,<br>learns what makes it happy and dreams about it at night. No Wi-Fi, no cloud, no app.</b></p>

<p align="center">
  <a href="https://twanapip.github.io/nibbo-robot/"><b>▶ Try the 3D simulator in your browser</b></a> ·
  <a href="#build-it">Build it</a> ·
  <a href="#flash-it">Flash it</a> ·
  <a href="#how-it-works">How it works</a>
</p>

<p align="center"><img src="media/simulator.jpg" alt="Nibbo Studio's 3D simulator: the robot, boxes and a person in a room" width="640"></p>

> **Status:** both firmwares compile and the full brain runs in the simulator. **First hardware builds are wanted.** If you build one, please open a *Build report* issue (there's a template) with what worked and what didn't.

---

## What it does

| | |
|---|---|
| **Feels** | 18 feelings (happy, curious, bored, sleepy, scared, angry, awe…) shown with 19 smooth animated eye expressions on a 0.96" OLED, a lift arm that moves with its mood, and a babbling robot voice that's different every time |
| **Sees** | finds people and movement with its camera, and obstacles with a laser distance sensor |
| **Hears** | voices, claps (double clap = "come play!") and loud bangs |
| **Feels touch** | petting (touch sensor), being shaken, bumped, tipped over or dropped |
| **Stays safe** | stops before obstacles and at table edges (cliff sensors on the wheel board react by themselves), notices free-fall, sleeps when the battery is low |
| **Learns** | Q-learning on the robot: it learns which moves make it happier (finding and facing you, getting petted) and which don't (bumping into things, edges). Every experience goes on the SD card; while it sleeps it replays old memories ("dreaming") |
| **Plays** | peek-a-boo, greets you when you come back, shows off now and then |

Everything runs on the robot. The web app **Nibbo Studio** (one HTML file, in `docs/`) has:
- **Wiring:** colour-coded diagram with a checklist per step
- **3D simulator:** the same brain as the robot, in a room or on a table, with obstacles and a "simulated friend"
- **Flash:** one-click USB flashing from Chrome/Edge (both firmwares are built in)
- **Test:** the robot checks every part and tells you which wire is wrong
- **Live:** watch its eyes, mood, arm, battery and learning while it plays
- **17 languages:** English, Español, Português, Français, Deutsch, Italiano, Русский, Türkçe, 中文, 日本語, 한국어, Tiếng Việt, Bahasa Indonesia, हिन्दी, বাংলা, العربية, اردو (pick from the menu, it remembers; links like `?lang=ja` open a language directly)

## Build it

Parts (about **$45–55** total at typical AliExpress prices; they vary):

| Part | Job | ≈ $ |
|---|---|---|
| Freenove ESP32-S3 CAM (N16R8: 16 MB flash, 8 MB PSRAM) + 16/32 GB micro-SD | brain, camera, memory | 16 |
| ESP32-C3 super mini | wheel board | 3 |
| TB6612FNG motor driver + 2× N20 gear motors + tracks or wheels | driving | 8 |
| 0.96" SSD1306 OLED (I2C) | eyes | 2 |
| MPU6050 / MPU6500 | shake, bump, tilt, free-fall | 2 |
| VL53L0X laser distance sensor | obstacles | 3 |
| 2× TCRT5000 modules | table-edge (cliff) sensors | 1 |
| INMP441 microphone | hearing | 2 |
| MAX98357A amp + 8 Ω 1–3 W speaker | voice | 3 |
| TTP223 touch sensor | petting | 0.5 |
| SG90 / MG90S micro servo | lift arm | 2 |
| 2× protected Li-ion cells + USB-C charger + MT3608 boost + switch | power | 8 |
| 1N5819 diode, 470–1000 µF + 470 µF + 100 µF + 2× 0.1 µF caps, 2× 100 kΩ | clean power, battery sensing | 1 |
| Chassis / 3D-printed body, perfboard, headers, wires | the rest | 5 |

Open **Nibbo Studio → Wiring** for the full step-by-step wiring with a checklist. Read the red safety notes first (set the MT3608 to 5.0 V *before* connecting anything).

## Flash it

**Easiest:** open Nibbo Studio in Chrome or Edge on a computer → **Flash** → plug in a board → click its button.

**Prebuilt images** are in [`firmware/bin`](firmware/bin) (flash at address `0x0`):
```bash
esptool.py --chip esp32s3 write_flash 0x0 firmware/bin/nibbo-brain-merged.bin
esptool.py --chip esp32c3 write_flash 0x0 firmware/bin/nibbo-motors-merged.bin
```

**From source:**
- **PlatformIO:** `cd firmware/nibbo_brain && pio run -t upload` (same for `nibbo_motors`)
- **Arduino IDE** (core 3.x): open `firmware/nibbo_brain/nibbo_brain.ino`. Board "ESP32S3 Dev Module", PSRAM "OPI PSRAM", Flash 16 MB, USB CDC On Boot: Disabled. Libraries: *Adafruit SSD1306*, *Adafruit GFX*, *VL53L0X* (Pololu). For `nibbo_motors.ino`: board "ESP32C3 Dev Module", USB CDC On Boot: Enabled.

Then **Test** in Nibbo Studio runs the self-test, and **Live** shows what it's thinking.

Serial commands (115200 baud): `t` self-test · `f` show all faces · `p` pause · `s` save brain · `q` print what it learned · `r` forget everything · `m` mic level · `i` info · `e` best moves only.

## How it works

```
 camera ─┐                                   ┌─► OLED eyes (19 expressions)
 mic ────┤   ESP32-S3 brain                  ├─► speaker (babble voice)
 touch ──┼─► senses → mood → feeling ────────┼─► lift arm (servo)    ┐
 IMU ────┤        ↓                          └─► wheels              ├─ ESP32-C3 wheel board
 laser ──┘   Q-learning (state = where you are ×                     │  (+ cliff sensors,
             heard you × mood) → think → act → reward = happier?     ┘     battery sensing)
             SD card: brain + every memory, replayed while asleep
```

- **One step ≈ 1 s:** it thinks (its eyes look where it's about to go; the closer the call, the longer it ponders), moves gently, then looks and listens.
- **Feelings:** happiness and energy drift back toward calm, so good and bad moments always matter. Reactions (startled, scared, angry…) show at once; moods hold for a few seconds so the face never flickers.
- **Reward:** "did that make me happier?" plus bonuses for facing you and penalties for bumps, edges and falls.
- The simulator runs **the same brain code** (ported 1:1), so you can watch it learn before you build anything.

## Contributing

Ideas that would help: translations (new languages or fixes from native speakers, see `i18n/`), hardware build reports, a 3D-printable body, new expressions and voices, rear cliff sensors, better person detection (e.g. ESP-WHO face detection). See [CONTRIBUTING.md](CONTRIBUTING.md).

## License and credits

Nibbo is free software under the **GNU AGPL-3.0** ([LICENSE](LICENSE)), because its eye animations are ported from
[esp32-eyes](https://github.com/playfultechnology/esp32-eyes) by Alastair Aitchison / Playful Technology (based on
[ESP32_Faces](https://github.com/luisllamasbinaburo/ESP32_Faces) by Luis Llamas). Other bundled code keeps its own
license; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

Nibbo is an independent hobby project inspired by desk robots like Anki's Cozmo. It is **not affiliated with, endorsed
by or connected to** Anki, Digital Dream Labs or any maker of commercial robots. All trademarks belong to their owners.

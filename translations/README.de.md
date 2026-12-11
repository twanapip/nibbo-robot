<p align="center"><a href="../README.md">English</a> · <a href="README.es.md">Español</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <b>Deutsch</b> · <a href="README.it.md">Italiano</a> · <a href="README.ru.md">Русский</a> · <a href="README.tr.md">Türkçe</a> · <a href="README.zh.md">中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.vi.md">Tiếng Việt</a> · <a href="README.id.md">Bahasa Indonesia</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.bn.md">বাংলা</a> · <a href="README.ar.md">العربية</a> · <a href="README.ur.md">اردو</a></p>

<p align="center"><img src="../media/logo.svg" alt="Nibbo" width="520"></p>

<div>

<p align="center"><b>Ein kleiner Schreibtischroboter mit Gefühlen für etwa 50 $. Er sieht dich, hört dich, spielt Kuckuck, lernt, was ihn glücklich macht, und träumt nachts davon. Kein WLAN, keine Cloud, keine App.</b></p>

<p align="center"><a href="https://twanapip.github.io/nibbo-robot/?lang=de"><b>▶ Probiere den 3D-Simulator im Browser (auf Deutsch)</b></a></p>

<p align="center"><img src="../media/simulator.jpg" alt="Nibbo Studio" width="640"></p>

> **Stand:** Beide Firmwares kompilieren, und das komplette Gehirn läuft im Simulator. **Erste echte Nachbauten gesucht:** Wenn du einen baust, eröffne ein *Build report*-Issue und erzähl, was funktioniert hat.

## Was er kann

- **Fühlt:** 18 Gefühle mit 19 animierten Augenausdrücken auf einem OLED, ein Arm, der sich mit seiner Stimmung bewegt, und eine brabbelnde Stimme, die jedes Mal anders klingt.
- **Sieht und hört:** findet Menschen und Bewegung mit der Kamera, Hindernisse mit einem Lasersensor; hört Stimmen, Klatschen (doppelt klatschen = „komm spielen!“) und laute Geräusche.
- **Spürt Berührung:** Streicheln, Schütteln, Stöße, Umkippen und Fallen.
- **Passt auf sich auf:** stoppt vor Hindernissen und an Tischkanten, erkennt freien Fall und schläft, wenn der Akku schwach ist.
- **Lernt:** Q-Learning direkt auf dem Roboter; jede Erfahrung landet auf der SD-Karte und wird im Schlaf wiederholt („Träume“).
- **Nibbo Studio** (in `docs/`): Schritt-für-Schritt-Verkabelung, 3D-Simulator mit demselben Gehirn, USB-Flashen mit einem Klick, Selbsttest und Live-Ansicht, in 17 Sprachen.

## Bau ihn

Teile für etwa 45–55 $ (vollständige Liste mit Preisen im [englischen README](../README.md#build-it) und im Start-Tab von Nibbo Studio). Folge dem Tab **Verkabelung** Schritt für Schritt und lies zuerst die roten Sicherheitshinweise: Stelle den MT3608 auf 5.0 V ein, *bevor* du irgendetwas anschließt.

## Flashen

Am einfachsten: Öffne Nibbo Studio in Chrome oder Edge auf einem Computer → **Flashen** → Platine anschließen → ihren Knopf klicken. Fertige Images liegen in [`firmware/bin`](../firmware/bin) (Adresse `0x0`):

</div>

```bash
esptool.py --chip esp32s3 write_flash 0x0 firmware/bin/nibbo-brain-merged.bin
esptool.py --chip esp32c3 write_flash 0x0 firmware/bin/nibbo-motors-merged.bin
```

<div>

## Lizenz

Freie Software unter der **GNU AGPL-3.0** ([LICENSE](../LICENSE)). Die Augenanimationen stammen aus [esp32-eyes](https://github.com/playfultechnology/esp32-eyes) (Alastair Aitchison / Playful Technology, nach Luis Llamas). Mehr in [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md).

Nibbo ist ein unabhängiges Hobbyprojekt, inspiriert von Schreibtischrobotern wie Ankis Cozmo. Es steht **in keiner Verbindung** zu Anki, Digital Dream Labs oder einem anderen Roboterhersteller. Marken gehören ihren Inhabern.

Übersetzungsfehler entdeckt? Korrigiere ihn in [`i18n/de.json`](../i18n/de.json) oder in dieser Datei und schick einen Pull Request.

</div>

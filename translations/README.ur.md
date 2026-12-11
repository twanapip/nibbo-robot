<p align="center"><a href="../README.md">English</a> · <a href="README.es.md">Español</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.it.md">Italiano</a> · <a href="README.ru.md">Русский</a> · <a href="README.tr.md">Türkçe</a> · <a href="README.zh.md">中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.vi.md">Tiếng Việt</a> · <a href="README.id.md">Bahasa Indonesia</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.bn.md">বাংলা</a> · <a href="README.ar.md">العربية</a> · <b>اردو</b></p>

<p align="center"><img src="../media/logo.svg" alt="Nibbo" width="520"></p>

<div dir="rtl">

<p align="center"><b>جذبات والا ایک چھوٹا ڈیسک روبوٹ، تقریباً 50 ڈالر میں۔ یہ آپ کو دیکھتا ہے، سنتا ہے، آنکھ مچولی کھیلتا ہے، سیکھتا ہے کہ اسے کیا خوش کرتا ہے اور رات کو اس کے خواب دیکھتا ہے۔ نہ Wi-Fi، نہ کلاؤڈ، نہ ایپ۔</b></p>

<p align="center"><a href="https://twanapip.github.io/nibbo-robot/?lang=ur"><b>▶ اپنے براؤزر میں 3D سمیولیٹر آزمائیں (اردو میں)</b></a></p>

<p align="center"><img src="../media/simulator.jpg" alt="Nibbo Studio" width="640"></p>

> **حالت:** دونوں فرم ویئر کمپائل ہوتے ہیں اور پورا دماغ سمیولیٹر میں چلتا ہے۔ **پہلی اصلی تعمیرات درکار ہیں:** اگر آپ ایک بنائیں تو *Build report* issue کھول کر بتائیں کیا چلا۔

## یہ کیا کرتا ہے

- **محسوس کرتا ہے:** 18 جذبات، OLED اسکرین پر آنکھوں کے 19 متحرک تاثرات، موڈ کے ساتھ ہلتا بازو اور ہر بار مختلف توتلی آواز۔
- **دیکھتا اور سنتا ہے:** کیمرے سے لوگوں اور حرکت کو، لیزر سینسر سے رکاوٹوں کو پہچانتا ہے؛ آوازیں، تالیاں (دو تالیاں = "آؤ کھیلیں!") اور دھماکے سنتا ہے۔
- **لمس محسوس کرتا ہے:** سہلانا، ہلانا، ٹکر، الٹنا اور گرنا۔
- **اپنا خیال رکھتا ہے:** رکاوٹوں اور میز کے کناروں پر رکتا ہے، آزاد گراوٹ پہچانتا ہے اور بیٹری کم ہونے پر سو جاتا ہے۔
- **سیکھتا ہے:** روبوٹ پر ہی Q-learning؛ ہر تجربہ SD کارڈ میں محفوظ کرتا ہے اور سوتے ہوئے دہراتا ہے ("خواب")۔
- **Nibbo Studio** (`docs/` میں): مرحلہ وار وائرنگ، اسی دماغ والا 3D سمیولیٹر، ایک کلک میں USB فلیشنگ، خود ٹیسٹ اور لائیو منظر، 17 زبانوں میں۔

## اسے بنائیں

پرزے تقریباً 45–55 ڈالر کے (قیمتوں کے ساتھ مکمل فہرست [انگریزی README](../README.md#build-it) اور Nibbo Studio کے آغاز ٹیب میں)۔ **وائرنگ** ٹیب کو مرحلہ وار اپنائیں اور پہلے سرخ حفاظتی ہدایات پڑھیں: کچھ بھی جوڑنے *سے پہلے* MT3608 کو 5.0 V پر سیٹ کریں۔

## اسے فلیش کریں

سب سے آسان: کمپیوٹر پر Chrome یا Edge میں Nibbo Studio کھولیں ← **فلیش** ← بورڈ لگائیں ← اس کا بٹن دبائیں۔ تیار امیجز [`firmware/bin`](../firmware/bin) میں ہیں (پتہ `0x0`):

</div>

```bash
esptool.py --chip esp32s3 write_flash 0x0 firmware/bin/nibbo-brain-merged.bin
esptool.py --chip esp32c3 write_flash 0x0 firmware/bin/nibbo-motors-merged.bin
```

<div dir="rtl">

## لائسنس

**GNU AGPL-3.0** کے تحت مفت سافٹ ویئر ([LICENSE](../LICENSE))۔ آنکھوں کی اینیمیشن [esp32-eyes](https://github.com/playfultechnology/esp32-eyes) سے لی گئی ہے (Alastair Aitchison / Playful Technology، Luis Llamas کے کام پر مبنی)۔ مزید [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md) میں۔

Nibbo ایک آزاد شوقیہ منصوبہ ہے جو Anki کے Cozmo جیسے ڈیسک روبوٹس سے متاثر ہے۔ یہ Anki، Digital Dream Labs یا کسی بھی روبوٹ بنانے والی کمپنی سے **وابستہ نہیں** ہے۔ ٹریڈ مارکس ان کے مالکان کے ہیں۔

ترجمے میں غلطی نظر آئی؟ اسے [`i18n/ur.json`](../i18n/ur.json) یا اس فائل میں درست کر کے pull request بھیجیں۔

</div>

<p align="center"><a href="../README.md">English</a> · <a href="README.es.md">Español</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.it.md">Italiano</a> · <a href="README.ru.md">Русский</a> · <a href="README.tr.md">Türkçe</a> · <a href="README.zh.md">中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.vi.md">Tiếng Việt</a> · <a href="README.id.md">Bahasa Indonesia</a> · <b>हिन्दी</b> · <a href="README.bn.md">বাংলা</a> · <a href="README.ar.md">العربية</a> · <a href="README.ur.md">اردو</a></p>

<p align="center"><img src="../media/logo.svg" alt="Nibbo" width="520"></p>

<div>

<p align="center"><b>भावनाओं वाला एक छोटा डेस्क रोबोट, लगभग $50 में। यह आपको देखता है, सुनता है, लुका-छिपी खेलता है, सीखता है कि उसे क्या खुश करता है और रात में उसके सपने देखता है। न Wi-Fi, न क्लाउड, न ऐप।</b></p>

<p align="center"><a href="https://twanapip.github.io/nibbo-robot/?lang=hi"><b>▶ अपने ब्राउज़र में 3D सिम्युलेटर आज़माएँ (हिन्दी में)</b></a></p>

<p align="center"><img src="../media/simulator.jpg" alt="Nibbo Studio" width="640"></p>

> **स्थिति:** दोनों फ़र्मवेयर कंपाइल होते हैं और पूरा दिमाग सिम्युलेटर में चलता है। **पहले असली निर्माण चाहिए:** अगर आप एक बनाएँ, तो *Build report* issue खोलकर बताएँ क्या चला।

## यह क्या करता है

- **भावनाएँ:** 18 भावनाएँ, OLED स्क्रीन पर आँखों के 19 एनिमेटेड भाव, मूड के साथ हिलता हाथ और हर बार अलग तुतलाती आवाज़।
- **देखता और सुनता है:** कैमरे से लोगों और हलचल को, लेज़र सेंसर से रुकावटों को पहचानता है; आवाज़ें, तालियाँ (दो ताली = "आओ खेलें!") और धमाके सुनता है।
- **स्पर्श महसूस करता है:** सहलाना, हिलाना, टक्कर, पलटना और गिरना।
- **अपना ध्यान रखता है:** रुकावटों और मेज़ के किनारों पर रुकता है, फ़्री-फ़ॉल पहचानता है और बैटरी कम होने पर सो जाता है।
- **सीखता है:** रोबोट पर ही Q-learning; हर अनुभव SD कार्ड में सहेजता है और सोते समय दोहराता है ("सपने")।
- **Nibbo Studio** (`docs/` में): चरण-दर-चरण वायरिंग, उसी दिमाग वाला 3D सिम्युलेटर, एक क्लिक में USB फ़्लैशिंग, स्व-परीक्षण और लाइव दृश्य, 17 भाषाओं में।

## इसे बनाएँ

पुर्ज़े लगभग $45–55 के (कीमतों के साथ पूरी सूची [अंग्रेज़ी README](../README.md#build-it) और Nibbo Studio के शुरुआत टैब में)। **वायरिंग** टैब को चरण-दर-चरण अपनाएँ और पहले लाल सुरक्षा निर्देश पढ़ें: कुछ भी जोड़ने *से पहले* MT3608 को 5.0 V पर सेट करें।

## इसे फ़्लैश करें

सबसे आसान: कंप्यूटर पर Chrome या Edge में Nibbo Studio खोलें → **फ़्लैश** → बोर्ड जोड़ें → उसका बटन दबाएँ। तैयार इमेज [`firmware/bin`](../firmware/bin) में हैं (पता `0x0`):

</div>

```bash
esptool.py --chip esp32s3 write_flash 0x0 firmware/bin/nibbo-brain-merged.bin
esptool.py --chip esp32c3 write_flash 0x0 firmware/bin/nibbo-motors-merged.bin
```

<div>

## लाइसेंस

**GNU AGPL-3.0** के तहत मुफ़्त सॉफ़्टवेयर ([LICENSE](../LICENSE))। आँखों के एनिमेशन [esp32-eyes](https://github.com/playfultechnology/esp32-eyes) से लिए गए हैं (Alastair Aitchison / Playful Technology, Luis Llamas के काम पर आधारित)। ज़्यादा जानकारी [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md) में।

Nibbo एक स्वतंत्र शौकिया प्रोजेक्ट है जो Anki के Cozmo जैसे डेस्क रोबोट से प्रेरित है। यह Anki, Digital Dream Labs या किसी रोबोट निर्माता से **संबद्ध नहीं है**। ट्रेडमार्क उनके मालिकों के हैं।

अनुवाद में गलती दिखी? उसे [`i18n/hi.json`](../i18n/hi.json) या इस फ़ाइल में ठीक करके pull request भेजें।

</div>

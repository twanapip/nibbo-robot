<p align="center"><a href="../README.md">English</a> · <a href="README.es.md">Español</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.it.md">Italiano</a> · <a href="README.ru.md">Русский</a> · <a href="README.tr.md">Türkçe</a> · <a href="README.zh.md">中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.vi.md">Tiếng Việt</a> · <a href="README.id.md">Bahasa Indonesia</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.bn.md">বাংলা</a> · <b>العربية</b> · <a href="README.ur.md">اردو</a></p>

<p align="center"><img src="../media/logo.svg" alt="Nibbo" width="520"></p>

<div dir="rtl">

<p align="center"><b>روبوت مكتب صغير له مشاعر، بتكلفة تقارب 50 دولارًا. يراك ويسمعك ويلعب الغميضة، ويتعلم ما يسعده ويحلم به ليلًا. بلا Wi-Fi ولا سحابة ولا تطبيق.</b></p>

<p align="center"><a href="https://twanapip.github.io/nibbo-robot/?lang=ar"><b>▶ جرّب المحاكي ثلاثي الأبعاد في متصفحك (بالعربية)</b></a></p>

<p align="center"><img src="../media/simulator.jpg" alt="Nibbo Studio" width="640"></p>

> **الحالة:** كلا البرنامجين الثابتين يُجمَّعان، والدماغ الكامل يعمل في المحاكي. **نبحث عن أول تجميعات حقيقية:** إذا صنعت واحدًا، افتح issue من نوع *Build report* وأخبرنا بما نجح.

## ماذا يفعل

- **يشعر:** 18 شعورًا مع 19 تعبيرًا متحركًا للعينين على شاشة OLED، وذراع تتحرك مع مزاجه، وصوت ثرثار يختلف في كل مرة.
- **يرى ويسمع:** يجد الناس والحركة بالكاميرا، والعوائق بحساس ليزر؛ ويسمع الأصوات والتصفيق (تصفيقتان = "تعال نلعب!") والضجيج القوي.
- **يشعر باللمس:** المداعبة والهز والاصطدام والانقلاب والسقوط.
- **يحمي نفسه:** يتوقف قبل العوائق وعند حواف الطاولة، ويلاحظ السقوط الحر، وينام عندما تضعف البطارية.
- **يتعلم:** خوارزمية Q-learning على الروبوت نفسه؛ يحفظ كل تجربة على بطاقة SD ويعيدها أثناء النوم ("يحلم").
- **Nibbo Studio** (في `docs/`): توصيل خطوة بخطوة، ومحاكٍ ثلاثي الأبعاد بنفس الدماغ، وبرمجة USB بنقرة، وفحص ذاتي، وعرض مباشر، بـ 17 لغة.

## اصنعه

القطع بنحو 45–55 دولارًا (القائمة الكاملة بالأسعار في [README الإنجليزي](../README.md#build-it) وفي تبويب البداية في Nibbo Studio). اتبع تبويب **التوصيل** خطوة بخطوة، واقرأ ملاحظات السلامة الحمراء أولًا: اضبط MT3608 على 5.0 V *قبل* توصيل أي شيء.

## برمجه

الأسهل: افتح Nibbo Studio في Chrome أو Edge على حاسوب ← **البرمجة** ← وصّل لوحة ← انقر زرها. الصور الجاهزة موجودة في [`firmware/bin`](../firmware/bin) (العنوان `0x0`):

</div>

```bash
esptool.py --chip esp32s3 write_flash 0x0 firmware/bin/nibbo-brain-merged.bin
esptool.py --chip esp32c3 write_flash 0x0 firmware/bin/nibbo-motors-merged.bin
```

<div dir="rtl">

## الترخيص

برنامج حر بموجب **GNU AGPL-3.0** ([LICENSE](../LICENSE)). رسوم العيون منقولة من [esp32-eyes](https://github.com/playfultechnology/esp32-eyes) (Alastair Aitchison / Playful Technology، استنادًا إلى Luis Llamas). المزيد في [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md).

Nibbo مشروع هواة مستقل مستوحى من روبوتات المكتب مثل Cozmo من Anki. وهو **غير تابع** لـ Anki أو Digital Dream Labs أو أي شركة روبوتات. العلامات التجارية ملك لأصحابها.

وجدت خطأ في الترجمة؟ صحّحه في [`i18n/ar.json`](../i18n/ar.json) أو في هذا الملف وأرسل pull request.

</div>

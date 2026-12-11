<p align="center"><a href="../README.md">English</a> · <a href="README.es.md">Español</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.it.md">Italiano</a> · <a href="README.ru.md">Русский</a> · <a href="README.tr.md">Türkçe</a> · <a href="README.zh.md">中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.vi.md">Tiếng Việt</a> · <a href="README.id.md">Bahasa Indonesia</a> · <a href="README.hi.md">हिन्दी</a> · <b>বাংলা</b> · <a href="README.ar.md">العربية</a> · <a href="README.ur.md">اردو</a></p>

<p align="center"><img src="../media/logo.svg" alt="Nibbo" width="520"></p>

<div>

<p align="center"><b>অনুভূতিওয়ালা একটি ছোট ডেস্ক রোবট, প্রায় 50 ডলারে। এটি আপনাকে দেখে, শোনে, লুকোচুরি খেলে, শেখে কী তাকে খুশি করে, আর রাতে তার স্বপ্ন দেখে। Wi-Fi নেই, ক্লাউড নেই, অ্যাপ নেই।</b></p>

<p align="center"><a href="https://twanapip.github.io/nibbo-robot/?lang=bn"><b>▶ ব্রাউজারে 3D সিমুলেটর চালিয়ে দেখুন (বাংলায়)</b></a></p>

<p align="center"><img src="../media/simulator.jpg" alt="Nibbo Studio" width="640"></p>

> **অবস্থা:** দুটি ফার্মওয়্যারই কম্পাইল হয় আর পুরো মস্তিষ্ক সিমুলেটরে চলে। **প্রথম আসল নির্মাতাদের খুঁজছি:** একটি বানালে *Build report* issue খুলে জানান কী কাজ করল।

## এটি কী করে

- **অনুভব করে:** 18টি অনুভূতি, OLED পর্দায় চোখের 19টি চলমান অভিব্যক্তি, মেজাজের সঙ্গে নড়া হাত, আর প্রতিবার আলাদা আধো আধো কণ্ঠ।
- **দেখে আর শোনে:** ক্যামেরা দিয়ে মানুষ আর নড়াচড়া, লেজার সেন্সর দিয়ে বাধা খুঁজে পায়; কথা, হাততালি (দুবার হাততালি = "এসো খেলি!") আর জোরে শব্দ শোনে।
- **ছোঁয়া টের পায়:** আদর, ঝাঁকুনি, ধাক্কা, উল্টে পড়া আর পড়ে যাওয়া।
- **নিজেকে সামলায়:** বাধা আর টেবিলের কিনারায় থামে, মুক্ত পতন টের পায়, আর ব্যাটারি কমলে ঘুমিয়ে পড়ে।
- **শেখে:** রোবটের ভেতরেই Q-লার্নিং; প্রতিটি অভিজ্ঞতা SD কার্ডে রাখে আর ঘুমের মধ্যে আবার ঝালিয়ে নেয় ("স্বপ্ন")।
- **Nibbo Studio** (`docs/`-এ): ধাপে ধাপে ওয়্যারিং, একই মস্তিষ্কের 3D সিমুলেটর, এক ক্লিকে USB ফ্ল্যাশ, স্ব-পরীক্ষা আর লাইভ দৃশ্য, 17টি ভাষায়।

## বানিয়ে ফেলুন

যন্ত্রাংশ প্রায় 45–55 ডলার (দামসহ পুরো তালিকা [ইংরেজি README](../README.md#build-it)-তে আর Nibbo Studio-র শুরু ট্যাবে)। **ওয়্যারিং** ট্যাব ধাপে ধাপে অনুসরণ করুন আর আগে লাল নিরাপত্তা নির্দেশনা পড়ুন: কিছু জোড়ার *আগে* MT3608-কে 5.0 V-এ সেট করুন।

## ফ্ল্যাশ করুন

সবচেয়ে সহজ: কম্পিউটারে Chrome বা Edge-এ Nibbo Studio খুলুন → **ফ্ল্যাশ** → একটি বোর্ড লাগান → তার বোতামে ক্লিক করুন। তৈরি ইমেজগুলো আছে [`firmware/bin`](../firmware/bin)-এ (ঠিকানা `0x0`):

</div>

```bash
esptool.py --chip esp32s3 write_flash 0x0 firmware/bin/nibbo-brain-merged.bin
esptool.py --chip esp32c3 write_flash 0x0 firmware/bin/nibbo-motors-merged.bin
```

<div>

## লাইসেন্স

**GNU AGPL-3.0**-এর অধীনে মুক্ত সফটওয়্যার ([LICENSE](../LICENSE))। চোখের অ্যানিমেশন [esp32-eyes](https://github.com/playfultechnology/esp32-eyes) থেকে নেওয়া (Alastair Aitchison / Playful Technology, Luis Llamas-এর কাজের ভিত্তিতে)। বিস্তারিত [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md)-এ।

Nibbo একটি স্বাধীন শখের প্রকল্প, যা Anki-র Cozmo-র মতো ডেস্ক রোবট থেকে অনুপ্রাণিত। এটি Anki, Digital Dream Labs বা কোনো রোবট নির্মাতার সঙ্গে **যুক্ত নয়**। ট্রেডমার্ক তাদের মালিকদের।

অনুবাদে ভুল পেয়েছেন? [`i18n/bn.json`](../i18n/bn.json) বা এই ফাইলে ঠিক করে pull request পাঠান।

</div>

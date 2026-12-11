<p align="center"><a href="../README.md">English</a> · <a href="README.es.md">Español</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.it.md">Italiano</a> · <a href="README.ru.md">Русский</a> · <a href="README.tr.md">Türkçe</a> · <a href="README.zh.md">中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.vi.md">Tiếng Việt</a> · <b>Bahasa Indonesia</b> · <a href="README.hi.md">हिन्दी</a> · <a href="README.bn.md">বাংলা</a> · <a href="README.ar.md">العربية</a> · <a href="README.ur.md">اردو</a></p>

<p align="center"><img src="../media/logo.svg" alt="Nibbo" width="520"></p>

<div>

<p align="center"><b>Robot meja kecil yang punya perasaan, sekitar $50. Ia melihatmu, mendengarmu, main cilukba, belajar apa yang membuatnya senang, dan memimpikannya di malam hari. Tanpa Wi-Fi, tanpa cloud, tanpa aplikasi.</b></p>

<p align="center"><a href="https://twanapip.github.io/nibbo-robot/?lang=id"><b>▶ Coba simulator 3D di browser-mu (Bahasa Indonesia)</b></a></p>

<p align="center"><img src="../media/simulator.jpg" alt="Nibbo Studio" width="640"></p>

> **Status:** kedua firmware bisa dikompilasi dan seluruh otaknya berjalan di simulator. **Mencari rakitan sungguhan pertama:** kalau kamu merakit satu, buka issue *Build report* dan ceritakan apa yang berhasil.

## Apa yang bisa dilakukannya

- **Merasa:** 18 perasaan dengan 19 ekspresi mata animasi di layar OLED, lengan yang bergerak sesuai suasana hati, dan suara celoteh yang berbeda setiap kali.
- **Melihat dan mendengar:** menemukan orang dan gerakan dengan kamera, rintangan dengan sensor laser; mendengar suara, tepuk tangan (tepuk dua kali = "ayo main!"), dan suara keras.
- **Merasakan sentuhan:** elusan, guncangan, benturan, terguling, dan jatuh.
- **Menjaga diri:** berhenti sebelum rintangan dan di tepi meja, menyadari jatuh bebas, dan tidur saat baterai lemah.
- **Belajar:** Q-learning langsung di robot; setiap pengalaman disimpan di kartu SD dan diulang saat tidur ("bermimpi").
- **Nibbo Studio** (di `docs/`): perkabelan langkah demi langkah, simulator 3D dengan otak yang sama, flashing USB sekali klik, tes mandiri, dan tampilan langsung, dalam 17 bahasa.

## Rakit

Komponen sekitar $45–55 (daftar lengkap dengan harga ada di [README bahasa Inggris](../README.md#build-it) dan tab Mulai di Nibbo Studio). Ikuti tab **Perkabelan** langkah demi langkah dan baca dulu catatan keselamatan merah: setel MT3608 ke 5.0 V *sebelum* menyambungkan apa pun.

## Flash

Paling mudah: buka Nibbo Studio di Chrome atau Edge di komputer → **Flash** → colokkan papan → klik tombolnya. Image siap pakai ada di [`firmware/bin`](../firmware/bin) (alamat `0x0`):

</div>

```bash
esptool.py --chip esp32s3 write_flash 0x0 firmware/bin/nibbo-brain-merged.bin
esptool.py --chip esp32c3 write_flash 0x0 firmware/bin/nibbo-motors-merged.bin
```

<div>

## Lisensi

Perangkat lunak bebas di bawah **GNU AGPL-3.0** ([LICENSE](../LICENSE)). Animasi mata diporting dari [esp32-eyes](https://github.com/playfultechnology/esp32-eyes) (Alastair Aitchison / Playful Technology, berdasarkan karya Luis Llamas). Selengkapnya di [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md).

Nibbo adalah proyek hobi independen yang terinspirasi robot meja seperti Cozmo dari Anki. Proyek ini **tidak berafiliasi** dengan Anki, Digital Dream Labs, atau pembuat robot mana pun. Merek dagang milik pemiliknya masing-masing.

Menemukan kesalahan terjemahan? Perbaiki di [`i18n/id.json`](../i18n/id.json) atau di file ini lalu kirim pull request.

</div>

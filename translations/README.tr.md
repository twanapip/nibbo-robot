<p align="center"><a href="../README.md">English</a> · <a href="README.es.md">Español</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.it.md">Italiano</a> · <a href="README.ru.md">Русский</a> · <b>Türkçe</b> · <a href="README.zh.md">中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.vi.md">Tiếng Việt</a> · <a href="README.id.md">Bahasa Indonesia</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.bn.md">বাংলা</a> · <a href="README.ar.md">العربية</a> · <a href="README.ur.md">اردو</a></p>

<p align="center"><img src="../media/logo.svg" alt="Nibbo" width="520"></p>

<div>

<p align="center"><b>Duyguları olan küçük bir masa robotu, yaklaşık 50 $'a. Sizi görür, duyar, ce-ee oynar, onu neyin mutlu ettiğini öğrenir ve geceleri rüyasında görür. Wi-Fi yok, bulut yok, uygulama yok.</b></p>

<p align="center"><a href="https://twanapip.github.io/nibbo-robot/?lang=tr"><b>▶ 3D simülatörü tarayıcınızda deneyin (Türkçe)</b></a></p>

<p align="center"><img src="../media/simulator.jpg" alt="Nibbo Studio" width="640"></p>

> **Durum:** İki yazılım da derleniyor ve beynin tamamı simülatörde çalışıyor. **İlk gerçek yapımlar aranıyor:** bir tane yaparsanız *Build report* issue'su açıp nelerin çalıştığını anlatın.

## Neler yapar

- **Hisseder:** 18 duygu, OLED ekranda 19 animasyonlu göz ifadesi, ruh hâliyle hareket eden bir kol ve her seferinde farklı gevezelik eden bir ses.
- **Görür ve duyar:** kamerasıyla insanları ve hareketi, lazer sensörüyle engelleri bulur; sesleri, alkışları (çift alkış = "gel oynayalım!") ve yüksek sesleri duyar.
- **Dokunmayı hisseder:** okşanma, sallanma, çarpma, devrilme ve düşme.
- **Kendini korur:** engellerin önünde ve masa kenarlarında durur, serbest düşüşü fark eder, pil azalınca uyur.
- **Öğrenir:** doğrudan robotta Q-öğrenme; her deneyimi SD karta kaydeder ve uyurken tekrar oynatır ("rüya").
- **Nibbo Studio** (`docs/` içinde): adım adım kablolama, aynı beyinle 3D simülatör, tek tıkla USB yükleme, öz test ve canlı görünüm, 17 dilde.

## Yapın

Parçalar yaklaşık 45–55 $ (fiyatlı tam liste [İngilizce README](../README.md#build-it) ve Nibbo Studio'nun Başlangıç sekmesinde). **Kablolama** sekmesini adım adım izleyin ve önce kırmızı güvenlik notlarını okuyun: herhangi bir şey bağlamadan *önce* MT3608'i 5.0 V'a ayarlayın.

## Yükleyin

En kolayı: Nibbo Studio'yu bir bilgisayarda Chrome veya Edge ile açın → **Yükle** → bir kart takın → düğmesine tıklayın. Hazır imajlar [`firmware/bin`](../firmware/bin) içinde (adres `0x0`):

</div>

```bash
esptool.py --chip esp32s3 write_flash 0x0 firmware/bin/nibbo-brain-merged.bin
esptool.py --chip esp32c3 write_flash 0x0 firmware/bin/nibbo-motors-merged.bin
```

<div>

## Lisans

**GNU AGPL-3.0** altında özgür yazılım ([LICENSE](../LICENSE)). Göz animasyonları [esp32-eyes](https://github.com/playfultechnology/esp32-eyes) projesinden aktarıldı (Alastair Aitchison / Playful Technology, Luis Llamas'ın çalışmasına dayanır). Ayrıntılar [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md) içinde.

Nibbo, Anki'nin Cozmo'su gibi masa robotlarından ilham alan bağımsız bir hobi projesidir. Anki, Digital Dream Labs veya herhangi bir robot üreticisiyle **bağlantılı değildir**. Markalar sahiplerine aittir.

Çeviri hatası mı gördünüz? [`i18n/tr.json`](../i18n/tr.json) dosyasında veya bu dosyada düzeltip pull request gönderin.

</div>

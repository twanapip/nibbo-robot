<p align="center"><a href="../README.md">English</a> · <a href="README.es.md">Español</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.it.md">Italiano</a> · <a href="README.ru.md">Русский</a> · <a href="README.tr.md">Türkçe</a> · <a href="README.zh.md">中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <b>Tiếng Việt</b> · <a href="README.id.md">Bahasa Indonesia</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.bn.md">বাংলা</a> · <a href="README.ar.md">العربية</a> · <a href="README.ur.md">اردو</a></p>

<p align="center"><img src="../media/logo.svg" alt="Nibbo" width="520"></p>

<div>

<p align="center"><b>Một robot để bàn nhỏ có cảm xúc, khoảng 50 $. Nó nhìn thấy bạn, nghe bạn, chơi ú òa, học điều gì làm nó vui và mơ về điều đó vào ban đêm. Không Wi-Fi, không đám mây, không ứng dụng.</b></p>

<p align="center"><a href="https://twanapip.github.io/nibbo-robot/?lang=vi"><b>▶ Thử trình mô phỏng 3D ngay trong trình duyệt (tiếng Việt)</b></a></p>

<p align="center"><img src="../media/simulator.jpg" alt="Nibbo Studio" width="640"></p>

> **Tình trạng:** cả hai firmware đều biên dịch được và toàn bộ bộ não chạy trong trình mô phỏng. **Đang tìm những bản lắp ráp thật đầu tiên:** nếu bạn làm một con, hãy mở issue *Build report* và kể điều gì chạy được.

## Nó làm được gì

- **Có cảm xúc:** 18 cảm xúc với 19 biểu cảm mắt chuyển động trên màn OLED, cánh tay cử động theo tâm trạng và giọng bập bẹ mỗi lần một khác.
- **Nhìn và nghe:** tìm người và chuyển động bằng camera, vật cản bằng cảm biến laser; nghe giọng nói, tiếng vỗ tay (vỗ hai lần = "lại chơi nào!") và tiếng động lớn.
- **Cảm nhận chạm:** vuốt ve, rung lắc, va chạm, bị lật và rơi.
- **Tự bảo vệ:** dừng trước vật cản và mép bàn, nhận ra khi rơi tự do, và đi ngủ khi pin yếu.
- **Học:** Q-learning ngay trên robot; lưu mọi trải nghiệm vào thẻ SD và ôn lại khi ngủ ("mơ").
- **Nibbo Studio** (trong `docs/`): đi dây từng bước, trình mô phỏng 3D cùng bộ não, nạp USB một cú bấm, tự kiểm tra và xem trực tiếp, bằng 17 ngôn ngữ.

## Tự làm

Linh kiện khoảng 45–55 $ (danh sách đầy đủ kèm giá ở [README tiếng Anh](../README.md#build-it) và thẻ Bắt đầu của Nibbo Studio). Làm theo thẻ **Đi dây** từng bước và đọc trước các lưu ý an toàn màu đỏ: chỉnh MT3608 về 5.0 V *trước khi* nối bất cứ thứ gì.

## Nạp chương trình

Dễ nhất: mở Nibbo Studio bằng Chrome hoặc Edge trên máy tính → **Nạp** → cắm một bo mạch → bấm nút của nó. Các bản dựng sẵn nằm trong [`firmware/bin`](../firmware/bin) (địa chỉ `0x0`):

</div>

```bash
esptool.py --chip esp32s3 write_flash 0x0 firmware/bin/nibbo-brain-merged.bin
esptool.py --chip esp32c3 write_flash 0x0 firmware/bin/nibbo-motors-merged.bin
```

<div>

## Giấy phép

Phần mềm tự do theo **GNU AGPL-3.0** ([LICENSE](../LICENSE)). Hoạt ảnh mắt được chuyển từ [esp32-eyes](https://github.com/playfultechnology/esp32-eyes) (Alastair Aitchison / Playful Technology, dựa trên Luis Llamas). Chi tiết trong [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md).

Nibbo là một dự án sở thích độc lập lấy cảm hứng từ các robot để bàn như Cozmo của Anki. Dự án **không liên kết** với Anki, Digital Dream Labs hay bất kỳ hãng robot nào. Các nhãn hiệu thuộc về chủ sở hữu của chúng.

Thấy lỗi dịch? Hãy sửa trong [`i18n/vi.json`](../i18n/vi.json) hoặc trong tệp này rồi gửi pull request.

</div>

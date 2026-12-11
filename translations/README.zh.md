<p align="center"><a href="../README.md">English</a> · <a href="README.es.md">Español</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.it.md">Italiano</a> · <a href="README.ru.md">Русский</a> · <a href="README.tr.md">Türkçe</a> · <b>中文</b> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.vi.md">Tiếng Việt</a> · <a href="README.id.md">Bahasa Indonesia</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.bn.md">বাংলা</a> · <a href="README.ar.md">العربية</a> · <a href="README.ur.md">اردو</a></p>

<p align="center"><img src="../media/logo.svg" alt="Nibbo" width="520"></p>

<div>

<p align="center"><b>一个有感情的小桌面机器人，成本约 50 美元。它能看见你、听见你、陪你玩躲猫猫，学习什么让它开心，夜里还会梦见这些。没有 Wi-Fi，没有云端，没有 App。</b></p>

<p align="center"><a href="https://twanapip.github.io/nibbo-robot/?lang=zh"><b>▶ 在浏览器里试玩 3D 模拟器（中文界面）</b></a></p>

<p align="center"><img src="../media/simulator.jpg" alt="Nibbo Studio" width="640"></p>

> **状态：**两个固件都能编译，完整的大脑在模拟器里运行。**征集第一批实机组装：**如果你做了一台，请开一个 *Build report* issue，告诉我们哪些能用。

## 它能做什么

- **有感情：**18 种情绪，OLED 屏上有 19 种动画眼睛表情，手臂随心情摆动，还有每次都不一样的咿呀声音。
- **能看能听：**用摄像头找人和动静，用激光传感器发现障碍物；能听见说话、拍手（拍两下 =“来玩吧！”）和巨响。
- **有触觉：**能感觉到抚摸、摇晃、碰撞、翻倒和跌落。
- **会保护自己：**在障碍物和桌边前停下，察觉自由落体，电量低时去睡觉。
- **会学习：**在机器人上直接运行 Q-learning；每段经历都存进 SD 卡，睡觉时再回放（“做梦”）。
- **Nibbo Studio**（在 `docs/` 里）：分步接线、运行同一个大脑的 3D 模拟器、一键 USB 烧录、自检和实时视图，支持 17 种语言。

## 动手做一台

零件约 45–55 美元（带价格的完整清单见[英文 README](../README.md#build-it) 和 Nibbo Studio 的“开始”页）。按照**接线**页一步步来，先读红色的安全提示：连接任何东西*之前*先把 MT3608 调到 5.0 V。

## 烧录

最简单：在电脑上用 Chrome 或 Edge 打开 Nibbo Studio → **烧录** → 接上一块板子 → 点它的按钮。编译好的镜像在 [`firmware/bin`](../firmware/bin)（地址 `0x0`）：

</div>

```bash
esptool.py --chip esp32s3 write_flash 0x0 firmware/bin/nibbo-brain-merged.bin
esptool.py --chip esp32c3 write_flash 0x0 firmware/bin/nibbo-motors-merged.bin
```

<div>

## 许可证

基于 **GNU AGPL-3.0** 的自由软件（[LICENSE](../LICENSE)）。眼睛动画移植自 [esp32-eyes](https://github.com/playfultechnology/esp32-eyes)（Alastair Aitchison / Playful Technology，基于 Luis Llamas 的作品）。详见 [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md)。

Nibbo 是一个独立的业余项目，灵感来自 Anki 的 Cozmo 等桌面机器人。它与 Anki、Digital Dream Labs 或任何机器人厂商**均无关联**。商标归各自所有者所有。

发现翻译错误？请在 [`i18n/zh.json`](../i18n/zh.json) 或本文件中修改并提交 pull request。

</div>

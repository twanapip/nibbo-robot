<p align="center"><a href="../README.md">English</a> · <a href="README.es.md">Español</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.it.md">Italiano</a> · <a href="README.ru.md">Русский</a> · <a href="README.tr.md">Türkçe</a> · <a href="README.zh.md">中文</a> · <b>日本語</b> · <a href="README.ko.md">한국어</a> · <a href="README.vi.md">Tiếng Việt</a> · <a href="README.id.md">Bahasa Indonesia</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.bn.md">বাংলা</a> · <a href="README.ar.md">العربية</a> · <a href="README.ur.md">اردو</a></p>

<p align="center"><img src="../media/logo.svg" alt="Nibbo" width="520"></p>

<div>

<p align="center"><b>気持ちを持った小さなデスクロボット、約 50 ドル。あなたを見て、声を聞き、いないいないばあで遊び、何がうれしいかを学び、夜にはその夢を見ます。Wi-Fi もクラウドもアプリも不要。</b></p>

<p align="center"><a href="https://twanapip.github.io/nibbo-robot/?lang=ja"><b>▶ ブラウザで 3D シミュレーターを試す（日本語）</b></a></p>

<p align="center"><img src="../media/simulator.jpg" alt="Nibbo Studio" width="640"></p>

> **状況：**2 つのファームウェアはどちらもコンパイルでき、頭脳全体がシミュレーターで動きます。**実機での最初の製作者を募集中：**作ったら *Build report* の issue を立てて、何が動いたか教えてください。

## できること

- **感じる：**18 の感情と、OLED に表示される 19 種類のアニメーションする目の表情、気分で動く腕、毎回ちがうおしゃべりな声。
- **見る・聞く：**カメラで人や動きを、レーザーセンサーで障害物を見つけ、声や拍手（2 回拍手 =「遊ぼう！」）、大きな音を聞きます。
- **触られるのを感じる：**なでる、揺らす、ぶつかる、倒れる、落ちる。
- **自分を守る：**障害物やテーブルの端で止まり、自由落下に気づき、バッテリーが減ると眠ります。
- **学ぶ：**ロボット上で直接 Q 学習。経験はすべて SD カードに保存し、眠っている間に思い返します（「夢」）。
- **Nibbo Studio**（`docs/` 内）：手順つき配線、同じ頭脳の 3D シミュレーター、ワンクリック USB 書き込み、自己診断、ライブ表示。17 言語対応。

## 作ってみよう

部品代は約 45–55 ドル（価格つきの全リストは[英語の README](../README.md#build-it) と Nibbo Studio の「はじめに」タブにあります）。**配線**タブに沿って進め、まず赤い安全上の注意を読んでください：何かをつなぐ*前に* MT3608 を 5.0 V に合わせます。

## 書き込む

いちばん簡単なのは、パソコンの Chrome か Edge で Nibbo Studio を開く → **書き込み** → ボードをつなぐ → そのボタンを押す、です。ビルド済みイメージは [`firmware/bin`](../firmware/bin) にあります（アドレス `0x0`）：

</div>

```bash
esptool.py --chip esp32s3 write_flash 0x0 firmware/bin/nibbo-brain-merged.bin
esptool.py --chip esp32c3 write_flash 0x0 firmware/bin/nibbo-motors-merged.bin
```

<div>

## ライセンス

**GNU AGPL-3.0** の自由ソフトウェアです（[LICENSE](../LICENSE)）。目のアニメーションは [esp32-eyes](https://github.com/playfultechnology/esp32-eyes)（Alastair Aitchison / Playful Technology、Luis Llamas の作品が元）から移植しています。詳しくは [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md)。

Nibbo は Anki の Cozmo のようなデスクトップロボットに触発された独立した趣味のプロジェクトです。Anki、Digital Dream Labs、その他のロボットメーカーとは**一切関係ありません**。商標は各所有者に帰属します。

翻訳のまちがいを見つけたら、[`i18n/ja.json`](../i18n/ja.json) かこのファイルを直してプルリクエストを送ってください。

</div>

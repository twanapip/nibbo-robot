<p align="center"><a href="../README.md">English</a> · <a href="README.es.md">Español</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.it.md">Italiano</a> · <a href="README.ru.md">Русский</a> · <a href="README.tr.md">Türkçe</a> · <a href="README.zh.md">中文</a> · <a href="README.ja.md">日本語</a> · <b>한국어</b> · <a href="README.vi.md">Tiếng Việt</a> · <a href="README.id.md">Bahasa Indonesia</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.bn.md">বাংলা</a> · <a href="README.ar.md">العربية</a> · <a href="README.ur.md">اردو</a></p>

<p align="center"><img src="../media/logo.svg" alt="Nibbo" width="520"></p>

<div>

<p align="center"><b>감정이 있는 작은 데스크 로봇, 약 50달러. 당신을 보고, 듣고, 까꿍 놀이를 하고, 무엇이 자신을 기쁘게 하는지 배우며, 밤에는 그 꿈을 꿉니다. Wi-Fi도, 클라우드도, 앱도 없습니다.</b></p>

<p align="center"><a href="https://twanapip.github.io/nibbo-robot/?lang=ko"><b>▶ 브라우저에서 3D 시뮬레이터 체험하기(한국어)</b></a></p>

<p align="center"><img src="../media/simulator.jpg" alt="Nibbo Studio" width="640"></p>

> **현재 상태:** 두 펌웨어 모두 컴파일되고, 두뇌 전체가 시뮬레이터에서 돌아갑니다. **첫 실물 제작자를 찾습니다:** 만들었다면 *Build report* 이슈를 열어 무엇이 됐는지 알려 주세요.

## 할 수 있는 것

- **느낍니다:** 18가지 감정, OLED에 보이는 19가지 움직이는 눈 표정, 기분에 따라 움직이는 팔, 매번 다른 옹알이 목소리.
- **보고 듣습니다:** 카메라로 사람과 움직임을, 레이저 센서로 장애물을 찾고, 목소리, 박수(두 번 = "놀자!"), 큰 소리를 듣습니다.
- **촉감을 느낍니다:** 쓰다듬기, 흔들기, 부딪힘, 넘어짐, 떨어짐.
- **스스로를 지킵니다:** 장애물과 테이블 가장자리에서 멈추고, 자유 낙하를 알아채고, 배터리가 부족하면 잠듭니다.
- **배웁니다:** 로봇 안에서 직접 Q-러닝을 하고, 모든 경험을 SD 카드에 저장해 자는 동안 다시 떠올립니다("꿈").
- **Nibbo Studio**(`docs/` 안): 단계별 배선, 같은 두뇌의 3D 시뮬레이터, 클릭 한 번 USB 굽기, 자가 진단, 라이브 화면을 17개 언어로.

## 만들어 보기

부품은 약 45–55달러입니다(가격이 포함된 전체 목록은 [영어 README](../README.md#build-it)와 Nibbo Studio의 시작 탭에 있습니다). **배선** 탭을 단계별로 따라 하되, 먼저 빨간 안전 안내를 읽으세요: 무엇이든 연결하기 *전에* MT3608을 5.0 V로 맞추세요.

## 굽기

가장 쉬운 방법: 컴퓨터의 Chrome 또는 Edge에서 Nibbo Studio를 열고 → **굽기** → 보드를 연결하고 → 해당 버튼을 누르세요. 미리 빌드된 이미지는 [`firmware/bin`](../firmware/bin)에 있습니다(주소 `0x0`):

</div>

```bash
esptool.py --chip esp32s3 write_flash 0x0 firmware/bin/nibbo-brain-merged.bin
esptool.py --chip esp32c3 write_flash 0x0 firmware/bin/nibbo-motors-merged.bin
```

<div>

## 라이선스

**GNU AGPL-3.0** 자유 소프트웨어입니다([LICENSE](../LICENSE)). 눈 애니메이션은 [esp32-eyes](https://github.com/playfultechnology/esp32-eyes)(Alastair Aitchison / Playful Technology, Luis Llamas의 작업 기반)에서 가져왔습니다. 자세한 내용은 [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md).

Nibbo는 Anki의 Cozmo 같은 데스크 로봇에서 영감을 받은 독립 취미 프로젝트입니다. Anki, Digital Dream Labs 또는 어떤 로봇 제조사와도 **관련이 없습니다**. 상표는 각 소유자의 것입니다.

번역 오류를 발견했나요? [`i18n/ko.json`](../i18n/ko.json)이나 이 파일에서 고친 뒤 풀 리퀘스트를 보내 주세요.

</div>

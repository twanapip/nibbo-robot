<p align="center"><a href="../README.md">English</a> · <a href="README.es.md">Español</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.it.md">Italiano</a> · <b>Русский</b> · <a href="README.tr.md">Türkçe</a> · <a href="README.zh.md">中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.vi.md">Tiếng Việt</a> · <a href="README.id.md">Bahasa Indonesia</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.bn.md">বাংলা</a> · <a href="README.ar.md">العربية</a> · <a href="README.ur.md">اردو</a></p>

<p align="center"><img src="../media/logo.svg" alt="Nibbo" width="520"></p>

<div>

<p align="center"><b>Маленький настольный робот с чувствами примерно за 50 $. Он видит и слышит вас, играет в прятки, учится тому, что его радует, и видит об этом сны. Без Wi-Fi, без облака, без приложения.</b></p>

<p align="center"><a href="https://twanapip.github.io/nibbo-robot/?lang=ru"><b>▶ Попробуйте 3D-симулятор в браузере (на русском)</b></a></p>

<p align="center"><img src="../media/simulator.jpg" alt="Nibbo Studio" width="640"></p>

> **Статус:** обе прошивки компилируются, и весь мозг работает в симуляторе. **Нужны первые реальные сборки:** если соберёте, откройте issue *Build report* и расскажите, что заработало.

## Что он умеет

- **Чувствует:** 18 чувств, 19 анимированных выражений глаз на OLED-экране, рука, которая двигается по настроению, и лепечущий голос, каждый раз разный.
- **Видит и слышит:** находит людей и движение камерой, препятствия — лазерным датчиком; слышит голоса, хлопки (двойной хлопок = «иди играть!») и громкие звуки.
- **Чувствует касания:** поглаживание, тряску, удары, опрокидывание и падение.
- **Бережёт себя:** останавливается перед препятствиями и у края стола, замечает свободное падение и засыпает при низком заряде.
- **Учится:** Q-learning прямо на роботе; каждый опыт сохраняется на SD-карту и прокручивается во сне («сны»).
- **Nibbo Studio** (в `docs/`): пошаговое подключение, 3D-симулятор с тем же мозгом, прошивка по USB в один клик, самопроверка и онлайн-просмотр, на 17 языках.

## Соберите его

Детали примерно на 45–55 $ (полный список с ценами — в [английском README](../README.md#build-it) и во вкладке «Начало» Nibbo Studio). Следуйте вкладке **Подключение** шаг за шагом и сначала прочитайте красные предупреждения: выставьте на MT3608 5.0 V *до* подключения чего-либо.

## Прошейте его

Проще всего: откройте Nibbo Studio в Chrome или Edge на компьютере → **Прошивка** → подключите плату → нажмите её кнопку. Готовые образы лежат в [`firmware/bin`](../firmware/bin) (адрес `0x0`):

</div>

```bash
esptool.py --chip esp32s3 write_flash 0x0 firmware/bin/nibbo-brain-merged.bin
esptool.py --chip esp32c3 write_flash 0x0 firmware/bin/nibbo-motors-merged.bin
```

<div>

## Лицензия

Свободное ПО под **GNU AGPL-3.0** ([LICENSE](../LICENSE)). Анимация глаз портирована из [esp32-eyes](https://github.com/playfultechnology/esp32-eyes) (Alastair Aitchison / Playful Technology, по мотивам Luis Llamas). Подробнее — в [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md).

Nibbo — независимый любительский проект, вдохновлённый настольными роботами вроде Cozmo от Anki. Он **не связан** с Anki, Digital Dream Labs или любым производителем роботов. Товарные знаки принадлежат их владельцам.

Нашли ошибку перевода? Исправьте её в [`i18n/ru.json`](../i18n/ru.json) или в этом файле и пришлите pull request.

</div>

<p align="center"><a href="../README.md">English</a> · <b>Español</b> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.it.md">Italiano</a> · <a href="README.ru.md">Русский</a> · <a href="README.tr.md">Türkçe</a> · <a href="README.zh.md">中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.vi.md">Tiếng Việt</a> · <a href="README.id.md">Bahasa Indonesia</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.bn.md">বাংলা</a> · <a href="README.ar.md">العربية</a> · <a href="README.ur.md">اردو</a></p>

<p align="center"><img src="../media/logo.svg" alt="Nibbo" width="520"></p>

<div>

<p align="center"><b>Un pequeño robot de escritorio con sentimientos, por unos 50 $. Te ve, te oye, juega al cucú, aprende qué le hace feliz y sueña con ello por la noche. Sin Wi-Fi, sin nube, sin app.</b></p>

<p align="center"><a href="https://twanapip.github.io/nibbo-robot/?lang=es"><b>▶ Prueba el simulador 3D en tu navegador (en español)</b></a></p>

<p align="center"><img src="../media/simulator.jpg" alt="Nibbo Studio" width="640"></p>

> **Estado:** los dos firmwares compilan y el cerebro completo funciona en el simulador. **Buscamos las primeras construcciones reales:** si construyes uno, abre un issue *Build report* contando qué funcionó.

## Qué hace

- **Siente:** 18 sentimientos con 19 expresiones de ojos animadas en una pantalla OLED, un brazo que se mueve según su ánimo y una voz balbuceante distinta cada vez.
- **Ve y oye:** encuentra personas y movimiento con su cámara, obstáculos con un sensor láser; oye voces, aplausos (doble aplauso = «¡ven a jugar!») y golpes.
- **Siente el tacto:** caricias, sacudidas, golpes, vuelcos y caídas.
- **Se cuida:** se detiene ante obstáculos y en los bordes de la mesa, nota la caída libre y duerme cuando le queda poca batería.
- **Aprende:** Q-learning en el propio robot; guarda cada experiencia en la tarjeta SD y la repasa mientras duerme («sueña»).
- **Nibbo Studio** (en `docs/`): cableado paso a paso, simulador 3D con el mismo cerebro, grabación USB con un clic, autoprueba y vista en vivo, en 17 idiomas.

## Constrúyelo

Piezas por unos 45–55 $ (lista completa con precios en el [README en inglés](../README.md#build-it) y en la pestaña Inicio de Nibbo Studio). Sigue la pestaña **Cableado** paso a paso y lee primero las notas de seguridad en rojo: ajusta el MT3608 a 5.0 V *antes* de conectar nada.

## Grábalo

Lo más fácil: abre Nibbo Studio en Chrome o Edge en un ordenador → **Grabar** → conecta una placa → pulsa su botón. Las imágenes ya compiladas están en [`firmware/bin`](../firmware/bin) (dirección `0x0`):

</div>

```bash
esptool.py --chip esp32s3 write_flash 0x0 firmware/bin/nibbo-brain-merged.bin
esptool.py --chip esp32c3 write_flash 0x0 firmware/bin/nibbo-motors-merged.bin
```

<div>

## Licencia

Software libre bajo **GNU AGPL-3.0** ([LICENSE](../LICENSE)). Las animaciones de ojos provienen de [esp32-eyes](https://github.com/playfultechnology/esp32-eyes) (Alastair Aitchison / Playful Technology, basado en Luis Llamas). Más en [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md).

Nibbo es un proyecto aficionado independiente inspirado en robots de escritorio como Cozmo de Anki. **No está afiliado** a Anki, Digital Dream Labs ni a ningún fabricante de robots. Las marcas pertenecen a sus dueños.

¿Ves un error de traducción? Corrígelo en [`i18n/es.json`](../i18n/es.json) o en este archivo y envía un pull request.

</div>

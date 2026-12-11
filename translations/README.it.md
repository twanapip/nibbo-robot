<p align="center"><a href="../README.md">English</a> · <a href="README.es.md">Español</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <b>Italiano</b> · <a href="README.ru.md">Русский</a> · <a href="README.tr.md">Türkçe</a> · <a href="README.zh.md">中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.vi.md">Tiếng Việt</a> · <a href="README.id.md">Bahasa Indonesia</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.bn.md">বাংলা</a> · <a href="README.ar.md">العربية</a> · <a href="README.ur.md">اردو</a></p>

<p align="center"><img src="../media/logo.svg" alt="Nibbo" width="520"></p>

<div>

<p align="center"><b>Un piccolo robot da scrivania con i sentimenti, per circa 50 $. Ti vede, ti sente, gioca a cucù, impara cosa lo rende felice e lo sogna di notte. Niente Wi-Fi, niente cloud, niente app.</b></p>

<p align="center"><a href="https://twanapip.github.io/nibbo-robot/?lang=it"><b>▶ Prova il simulatore 3D nel browser (in italiano)</b></a></p>

<p align="center"><img src="../media/simulator.jpg" alt="Nibbo Studio" width="640"></p>

> **Stato:** entrambi i firmware compilano e il cervello completo gira nel simulatore. **Cerchiamo i primi montaggi reali:** se ne costruisci uno, apri un issue *Build report* e racconta cosa ha funzionato.

## Cosa fa

- **Prova sentimenti:** 18 sentimenti con 19 espressioni degli occhi animate su un OLED, un braccio che si muove con il suo umore e una voce che balbetta, diversa ogni volta.
- **Vede e sente:** trova persone e movimento con la fotocamera, ostacoli con un sensore laser; sente voci, applausi (doppio applauso = "vieni a giocare!") e rumori forti.
- **Sente il tocco:** carezze, scosse, urti, ribaltamenti e cadute.
- **Si protegge:** si ferma davanti agli ostacoli e ai bordi del tavolo, nota la caduta libera e dorme quando la batteria è scarica.
- **Impara:** Q-learning direttamente sul robot; salva ogni esperienza sulla scheda SD e la ripassa mentre dorme ("sogna").
- **Nibbo Studio** (in `docs/`): cablaggio passo per passo, simulatore 3D con lo stesso cervello, programmazione USB con un clic, autotest e vista live, in 17 lingue.

## Costruiscilo

Componenti per circa 45–55 $ (lista completa con prezzi nel [README in inglese](../README.md#build-it) e nella scheda Inizio di Nibbo Studio). Segui la scheda **Cablaggio** passo per passo e leggi prima le note di sicurezza in rosso: regola il MT3608 a 5.0 V *prima* di collegare qualsiasi cosa.

## Programmalo

La via più semplice: apri Nibbo Studio in Chrome o Edge su un computer → **Programma** → collega una scheda → clicca il suo pulsante. Le immagini già compilate sono in [`firmware/bin`](../firmware/bin) (indirizzo `0x0`):

</div>

```bash
esptool.py --chip esp32s3 write_flash 0x0 firmware/bin/nibbo-brain-merged.bin
esptool.py --chip esp32c3 write_flash 0x0 firmware/bin/nibbo-motors-merged.bin
```

<div>

## Licenza

Software libero sotto **GNU AGPL-3.0** ([LICENSE](../LICENSE)). Le animazioni degli occhi provengono da [esp32-eyes](https://github.com/playfultechnology/esp32-eyes) (Alastair Aitchison / Playful Technology, basato su Luis Llamas). Dettagli in [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md).

Nibbo è un progetto amatoriale indipendente ispirato a robot da scrivania come Cozmo di Anki. **Non è affiliato** con Anki, Digital Dream Labs o qualsiasi produttore di robot. I marchi appartengono ai rispettivi proprietari.

Hai trovato un errore di traduzione? Correggilo in [`i18n/it.json`](../i18n/it.json) o in questo file e invia una pull request.

</div>

<p align="center"><a href="../README.md">English</a> · <a href="README.es.md">Español</a> · <a href="README.pt.md">Português</a> · <b>Français</b> · <a href="README.de.md">Deutsch</a> · <a href="README.it.md">Italiano</a> · <a href="README.ru.md">Русский</a> · <a href="README.tr.md">Türkçe</a> · <a href="README.zh.md">中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.vi.md">Tiếng Việt</a> · <a href="README.id.md">Bahasa Indonesia</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.bn.md">বাংলা</a> · <a href="README.ar.md">العربية</a> · <a href="README.ur.md">اردو</a></p>

<p align="center"><img src="../media/logo.svg" alt="Nibbo" width="520"></p>

<div>

<p align="center"><b>Un petit robot de bureau qui a des sentiments, pour environ 50 $. Il vous voit, vous entend, joue à coucou, apprend ce qui le rend heureux et en rêve la nuit. Sans Wi-Fi, sans cloud, sans appli.</b></p>

<p align="center"><a href="https://twanapip.github.io/nibbo-robot/?lang=fr"><b>▶ Essayez le simulateur 3D dans votre navigateur (en français)</b></a></p>

<p align="center"><img src="../media/simulator.jpg" alt="Nibbo Studio" width="640"></p>

> **État :** les deux firmwares compilent et le cerveau complet tourne dans le simulateur. **Premières constructions réelles recherchées :** si vous en construisez un, ouvrez un issue *Build report* pour dire ce qui a marché.

## Ce qu'il fait

- **Ressent :** 18 sentiments, 19 expressions des yeux animées sur un écran OLED, un bras qui bouge selon son humeur et une voix babillante différente à chaque fois.
- **Voit et entend :** trouve les gens et le mouvement avec sa caméra, les obstacles avec un capteur laser ; entend les voix, les applaudissements (double clap = « viens jouer ! ») et les gros bruits.
- **Sent le toucher :** caresses, secousses, chocs, basculements et chutes.
- **Reste prudent :** s'arrête devant les obstacles et au bord de la table, détecte la chute libre et dort quand la batterie est faible.
- **Apprend :** Q-learning sur le robot lui-même ; chaque expérience est gardée sur la carte SD et rejouée pendant son sommeil (il « rêve »).
- **Nibbo Studio** (dans `docs/`) : câblage pas à pas, simulateur 3D avec le même cerveau, flashage USB en un clic, autotest et vue en direct, en 17 langues.

## Construisez-le

Pièces pour environ 45–55 $ (liste complète avec prix dans le [README anglais](../README.md#build-it) et dans l'onglet Accueil de Nibbo Studio). Suivez l'onglet **Câblage** pas à pas et lisez d'abord les consignes de sécurité en rouge : réglez le MT3608 sur 5.0 V *avant* de brancher quoi que ce soit.

## Flashez-le

Le plus simple : ouvrez Nibbo Studio dans Chrome ou Edge sur un ordinateur → **Flasher** → branchez une carte → cliquez sur son bouton. Les images précompilées sont dans [`firmware/bin`](../firmware/bin) (adresse `0x0`) :

</div>

```bash
esptool.py --chip esp32s3 write_flash 0x0 firmware/bin/nibbo-brain-merged.bin
esptool.py --chip esp32c3 write_flash 0x0 firmware/bin/nibbo-motors-merged.bin
```

<div>

## Licence

Logiciel libre sous **GNU AGPL-3.0** ([LICENSE](../LICENSE)). Les animations des yeux viennent de [esp32-eyes](https://github.com/playfultechnology/esp32-eyes) (Alastair Aitchison / Playful Technology, d'après Luis Llamas). Plus dans [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md).

Nibbo est un projet amateur indépendant inspiré de robots de bureau comme le Cozmo d'Anki. Il n'a **aucun lien** avec Anki, Digital Dream Labs ni aucun fabricant de robots. Les marques appartiennent à leurs propriétaires.

Une erreur de traduction ? Corrigez-la dans [`i18n/fr.json`](../i18n/fr.json) ou dans ce fichier et envoyez une pull request.

</div>

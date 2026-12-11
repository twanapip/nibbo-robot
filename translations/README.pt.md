<p align="center"><a href="../README.md">English</a> · <a href="README.es.md">Español</a> · <b>Português</b> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.it.md">Italiano</a> · <a href="README.ru.md">Русский</a> · <a href="README.tr.md">Türkçe</a> · <a href="README.zh.md">中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.vi.md">Tiếng Việt</a> · <a href="README.id.md">Bahasa Indonesia</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.bn.md">বাংলা</a> · <a href="README.ar.md">العربية</a> · <a href="README.ur.md">اردو</a></p>

<p align="center"><img src="../media/logo.svg" alt="Nibbo" width="520"></p>

<div>

<p align="center"><b>Um robozinho de mesa com sentimentos, por cerca de US$ 50. Ele vê você, ouve você, brinca de esconde-esconde, aprende o que o deixa feliz e sonha com isso à noite. Sem Wi-Fi, sem nuvem, sem app.</b></p>

<p align="center"><a href="https://twanapip.github.io/nibbo-robot/?lang=pt"><b>▶ Experimente o simulador 3D no navegador (em português)</b></a></p>

<p align="center"><img src="../media/simulator.jpg" alt="Nibbo Studio" width="640"></p>

> **Status:** os dois firmwares compilam e o cérebro completo roda no simulador. **Procuramos as primeiras montagens reais:** se montar um, abra um issue *Build report* contando o que funcionou.

## O que ele faz

- **Sente:** 18 sentimentos com 19 expressões de olhos animadas numa tela OLED, um braço que se move conforme o humor e uma voz de balbucio diferente a cada vez.
- **Vê e ouve:** encontra pessoas e movimento com a câmera, obstáculos com um sensor laser; ouve vozes, palmas (palma dupla = "vem brincar!") e barulhos fortes.
- **Sente o toque:** carinho, sacudidas, batidas, tombos e quedas.
- **Se protege:** para diante de obstáculos e nas bordas da mesa, percebe queda livre e dorme quando a bateria está fraca.
- **Aprende:** Q-learning no próprio robô; guarda cada experiência no cartão SD e revisa enquanto dorme ("sonha").
- **Nibbo Studio** (em `docs/`): fiação passo a passo, simulador 3D com o mesmo cérebro, gravação USB com um clique, autoteste e visão ao vivo, em 17 idiomas.

## Monte o seu

Peças por cerca de US$ 45–55 (lista completa com preços no [README em inglês](../README.md#build-it) e na aba Início do Nibbo Studio). Siga a aba **Fiação** passo a passo e leia antes as notas de segurança em vermelho: ajuste o MT3608 para 5.0 V *antes* de ligar qualquer coisa.

## Grave

Mais fácil: abra o Nibbo Studio no Chrome ou Edge num computador → **Gravar** → conecte uma placa → clique no botão dela. As imagens prontas estão em [`firmware/bin`](../firmware/bin) (endereço `0x0`):

</div>

```bash
esptool.py --chip esp32s3 write_flash 0x0 firmware/bin/nibbo-brain-merged.bin
esptool.py --chip esp32c3 write_flash 0x0 firmware/bin/nibbo-motors-merged.bin
```

<div>

## Licença

Software livre sob a **GNU AGPL-3.0** ([LICENSE](../LICENSE)). As animações dos olhos vêm do [esp32-eyes](https://github.com/playfultechnology/esp32-eyes) (Alastair Aitchison / Playful Technology, baseado em Luis Llamas). Mais em [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md).

Nibbo é um projeto amador independente inspirado em robôs de mesa como o Cozmo da Anki. **Não é afiliado** à Anki, à Digital Dream Labs nem a nenhum fabricante de robôs. As marcas pertencem aos seus donos.

Viu um erro de tradução? Corrija em [`i18n/pt.json`](../i18n/pt.json) ou neste arquivo e envie um pull request.

</div>

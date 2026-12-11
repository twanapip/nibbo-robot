#!/usr/bin/env python3
"""Write translations/README.<code>.md from the texts below (one shared layout)."""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://twanapip.github.io/nibbo-robot/"
NAMES = [("en", "English", "../README.md"), ("es", "Español", "README.es.md"), ("pt", "Português", "README.pt.md"),
         ("fr", "Français", "README.fr.md"), ("de", "Deutsch", "README.de.md"), ("it", "Italiano", "README.it.md"), ("ru", "Русский", "README.ru.md"),
         ("tr", "Türkçe", "README.tr.md"), ("zh", "中文", "README.zh.md"), ("ja", "日本語", "README.ja.md"),
         ("ko", "한국어", "README.ko.md"), ("vi", "Tiếng Việt", "README.vi.md"), ("id", "Bahasa Indonesia", "README.id.md"),
         ("hi", "हिन्दी", "README.hi.md"), ("bn", "বাংলা", "README.bn.md"),
         ("ar", "العربية", "README.ar.md"), ("ur", "اردو", "README.ur.md")]
RTL = {"ar", "ur"}

T = {
"es": dict(
 tag="Un pequeño robot de escritorio con sentimientos, por unos 50 $. Te ve, te oye, juega al cucú, aprende qué le hace feliz y sueña con ello por la noche. Sin Wi-Fi, sin nube, sin app.",
 try_="▶ Prueba el simulador 3D en tu navegador (en español)",
 status="**Estado:** los dos firmwares compilan y el cerebro completo funciona en el simulador. **Buscamos las primeras construcciones reales:** si construyes uno, abre un issue *Build report* contando qué funcionó.",
 what="Qué hace",
 bullets=["**Siente:** 18 sentimientos con 19 expresiones de ojos animadas en una pantalla OLED, un brazo que se mueve según su ánimo y una voz balbuceante distinta cada vez.",
          "**Ve y oye:** encuentra personas y movimiento con su cámara, obstáculos con un sensor láser; oye voces, aplausos (doble aplauso = «¡ven a jugar!») y golpes.",
          "**Siente el tacto:** caricias, sacudidas, golpes, vuelcos y caídas.",
          "**Se cuida:** se detiene ante obstáculos y en los bordes de la mesa, nota la caída libre y duerme cuando le queda poca batería.",
          "**Aprende:** Q-learning en el propio robot; guarda cada experiencia en la tarjeta SD y la repasa mientras duerme («sueña»).",
          "**Nibbo Studio** (en `docs/`): cableado paso a paso, simulador 3D con el mismo cerebro, grabación USB con un clic, autoprueba y vista en vivo, en 17 idiomas."],
 build="Constrúyelo",
 build_t="Piezas por unos 45–55 $ (lista completa con precios en el [README en inglés](../README.md#build-it) y en la pestaña Inicio de Nibbo Studio). Sigue la pestaña **Cableado** paso a paso y lee primero las notas de seguridad en rojo: ajusta el MT3608 a 5.0 V *antes* de conectar nada.",
 flash="Grábalo",
 flash_t="Lo más fácil: abre Nibbo Studio en Chrome o Edge en un ordenador → **Grabar** → conecta una placa → pulsa su botón. Las imágenes ya compiladas están en [`firmware/bin`](../firmware/bin) (dirección `0x0`):",
 lic="Licencia",
 lic_t="Software libre bajo **GNU AGPL-3.0** ([LICENSE](../LICENSE)). Las animaciones de ojos provienen de [esp32-eyes](https://github.com/playfultechnology/esp32-eyes) (Alastair Aitchison / Playful Technology, basado en Luis Llamas). Más en [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md).",
 disc="Nibbo es un proyecto aficionado independiente inspirado en robots de escritorio como Cozmo de Anki. **No está afiliado** a Anki, Digital Dream Labs ni a ningún fabricante de robots. Las marcas pertenecen a sus dueños.",
 trans="¿Ves un error de traducción? Corrígelo en [`i18n/es.json`](../i18n/es.json) o en este archivo y envía un pull request."),
"pt": dict(
 tag="Um robozinho de mesa com sentimentos, por cerca de US$ 50. Ele vê você, ouve você, brinca de esconde-esconde, aprende o que o deixa feliz e sonha com isso à noite. Sem Wi-Fi, sem nuvem, sem app.",
 try_="▶ Experimente o simulador 3D no navegador (em português)",
 status="**Status:** os dois firmwares compilam e o cérebro completo roda no simulador. **Procuramos as primeiras montagens reais:** se montar um, abra um issue *Build report* contando o que funcionou.",
 what="O que ele faz",
 bullets=["**Sente:** 18 sentimentos com 19 expressões de olhos animadas numa tela OLED, um braço que se move conforme o humor e uma voz de balbucio diferente a cada vez.",
          "**Vê e ouve:** encontra pessoas e movimento com a câmera, obstáculos com um sensor laser; ouve vozes, palmas (palma dupla = \"vem brincar!\") e barulhos fortes.",
          "**Sente o toque:** carinho, sacudidas, batidas, tombos e quedas.",
          "**Se protege:** para diante de obstáculos e nas bordas da mesa, percebe queda livre e dorme quando a bateria está fraca.",
          "**Aprende:** Q-learning no próprio robô; guarda cada experiência no cartão SD e revisa enquanto dorme (\"sonha\").",
          "**Nibbo Studio** (em `docs/`): fiação passo a passo, simulador 3D com o mesmo cérebro, gravação USB com um clique, autoteste e visão ao vivo, em 17 idiomas."],
 build="Monte o seu",
 build_t="Peças por cerca de US$ 45–55 (lista completa com preços no [README em inglês](../README.md#build-it) e na aba Início do Nibbo Studio). Siga a aba **Fiação** passo a passo e leia antes as notas de segurança em vermelho: ajuste o MT3608 para 5.0 V *antes* de ligar qualquer coisa.",
 flash="Grave",
 flash_t="Mais fácil: abra o Nibbo Studio no Chrome ou Edge num computador → **Gravar** → conecte uma placa → clique no botão dela. As imagens prontas estão em [`firmware/bin`](../firmware/bin) (endereço `0x0`):",
 lic="Licença",
 lic_t="Software livre sob a **GNU AGPL-3.0** ([LICENSE](../LICENSE)). As animações dos olhos vêm do [esp32-eyes](https://github.com/playfultechnology/esp32-eyes) (Alastair Aitchison / Playful Technology, baseado em Luis Llamas). Mais em [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md).",
 disc="Nibbo é um projeto amador independente inspirado em robôs de mesa como o Cozmo da Anki. **Não é afiliado** à Anki, à Digital Dream Labs nem a nenhum fabricante de robôs. As marcas pertencem aos seus donos.",
 trans="Viu um erro de tradução? Corrija em [`i18n/pt.json`](../i18n/pt.json) ou neste arquivo e envie um pull request."),
"fr": dict(
 tag="Un petit robot de bureau qui a des sentiments, pour environ 50 $. Il vous voit, vous entend, joue à coucou, apprend ce qui le rend heureux et en rêve la nuit. Sans Wi-Fi, sans cloud, sans appli.",
 try_="▶ Essayez le simulateur 3D dans votre navigateur (en français)",
 status="**État :** les deux firmwares compilent et le cerveau complet tourne dans le simulateur. **Premières constructions réelles recherchées :** si vous en construisez un, ouvrez un issue *Build report* pour dire ce qui a marché.",
 what="Ce qu'il fait",
 bullets=["**Ressent :** 18 sentiments, 19 expressions des yeux animées sur un écran OLED, un bras qui bouge selon son humeur et une voix babillante différente à chaque fois.",
          "**Voit et entend :** trouve les gens et le mouvement avec sa caméra, les obstacles avec un capteur laser ; entend les voix, les applaudissements (double clap = « viens jouer ! ») et les gros bruits.",
          "**Sent le toucher :** caresses, secousses, chocs, basculements et chutes.",
          "**Reste prudent :** s'arrête devant les obstacles et au bord de la table, détecte la chute libre et dort quand la batterie est faible.",
          "**Apprend :** Q-learning sur le robot lui-même ; chaque expérience est gardée sur la carte SD et rejouée pendant son sommeil (il « rêve »).",
          "**Nibbo Studio** (dans `docs/`) : câblage pas à pas, simulateur 3D avec le même cerveau, flashage USB en un clic, autotest et vue en direct, en 17 langues."],
 build="Construisez-le",
 build_t="Pièces pour environ 45–55 $ (liste complète avec prix dans le [README anglais](../README.md#build-it) et dans l'onglet Accueil de Nibbo Studio). Suivez l'onglet **Câblage** pas à pas et lisez d'abord les consignes de sécurité en rouge : réglez le MT3608 sur 5.0 V *avant* de brancher quoi que ce soit.",
 flash="Flashez-le",
 flash_t="Le plus simple : ouvrez Nibbo Studio dans Chrome ou Edge sur un ordinateur → **Flasher** → branchez une carte → cliquez sur son bouton. Les images précompilées sont dans [`firmware/bin`](../firmware/bin) (adresse `0x0`) :",
 lic="Licence",
 lic_t="Logiciel libre sous **GNU AGPL-3.0** ([LICENSE](../LICENSE)). Les animations des yeux viennent de [esp32-eyes](https://github.com/playfultechnology/esp32-eyes) (Alastair Aitchison / Playful Technology, d'après Luis Llamas). Plus dans [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md).",
 disc="Nibbo est un projet amateur indépendant inspiré de robots de bureau comme le Cozmo d'Anki. Il n'a **aucun lien** avec Anki, Digital Dream Labs ni aucun fabricant de robots. Les marques appartiennent à leurs propriétaires.",
 trans="Une erreur de traduction ? Corrigez-la dans [`i18n/fr.json`](../i18n/fr.json) ou dans ce fichier et envoyez une pull request."),
"ru": dict(
 tag="Маленький настольный робот с чувствами примерно за 50 $. Он видит и слышит вас, играет в прятки, учится тому, что его радует, и видит об этом сны. Без Wi-Fi, без облака, без приложения.",
 try_="▶ Попробуйте 3D-симулятор в браузере (на русском)",
 status="**Статус:** обе прошивки компилируются, и весь мозг работает в симуляторе. **Нужны первые реальные сборки:** если соберёте, откройте issue *Build report* и расскажите, что заработало.",
 what="Что он умеет",
 bullets=["**Чувствует:** 18 чувств, 19 анимированных выражений глаз на OLED-экране, рука, которая двигается по настроению, и лепечущий голос, каждый раз разный.",
          "**Видит и слышит:** находит людей и движение камерой, препятствия — лазерным датчиком; слышит голоса, хлопки (двойной хлопок = «иди играть!») и громкие звуки.",
          "**Чувствует касания:** поглаживание, тряску, удары, опрокидывание и падение.",
          "**Бережёт себя:** останавливается перед препятствиями и у края стола, замечает свободное падение и засыпает при низком заряде.",
          "**Учится:** Q-learning прямо на роботе; каждый опыт сохраняется на SD-карту и прокручивается во сне («сны»).",
          "**Nibbo Studio** (в `docs/`): пошаговое подключение, 3D-симулятор с тем же мозгом, прошивка по USB в один клик, самопроверка и онлайн-просмотр, на 17 языках."],
 build="Соберите его",
 build_t="Детали примерно на 45–55 $ (полный список с ценами — в [английском README](../README.md#build-it) и во вкладке «Начало» Nibbo Studio). Следуйте вкладке **Подключение** шаг за шагом и сначала прочитайте красные предупреждения: выставьте на MT3608 5.0 V *до* подключения чего-либо.",
 flash="Прошейте его",
 flash_t="Проще всего: откройте Nibbo Studio в Chrome или Edge на компьютере → **Прошивка** → подключите плату → нажмите её кнопку. Готовые образы лежат в [`firmware/bin`](../firmware/bin) (адрес `0x0`):",
 lic="Лицензия",
 lic_t="Свободное ПО под **GNU AGPL-3.0** ([LICENSE](../LICENSE)). Анимация глаз портирована из [esp32-eyes](https://github.com/playfultechnology/esp32-eyes) (Alastair Aitchison / Playful Technology, по мотивам Luis Llamas). Подробнее — в [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md).",
 disc="Nibbo — независимый любительский проект, вдохновлённый настольными роботами вроде Cozmo от Anki. Он **не связан** с Anki, Digital Dream Labs или любым производителем роботов. Товарные знаки принадлежат их владельцам.",
 trans="Нашли ошибку перевода? Исправьте её в [`i18n/ru.json`](../i18n/ru.json) или в этом файле и пришлите pull request."),
"zh": dict(
 tag="一个有感情的小桌面机器人，成本约 50 美元。它能看见你、听见你、陪你玩躲猫猫，学习什么让它开心，夜里还会梦见这些。没有 Wi-Fi，没有云端，没有 App。",
 try_="▶ 在浏览器里试玩 3D 模拟器（中文界面）",
 status="**状态：**两个固件都能编译，完整的大脑在模拟器里运行。**征集第一批实机组装：**如果你做了一台，请开一个 *Build report* issue，告诉我们哪些能用。",
 what="它能做什么",
 bullets=["**有感情：**18 种情绪，OLED 屏上有 19 种动画眼睛表情，手臂随心情摆动，还有每次都不一样的咿呀声音。",
          "**能看能听：**用摄像头找人和动静，用激光传感器发现障碍物；能听见说话、拍手（拍两下 =“来玩吧！”）和巨响。",
          "**有触觉：**能感觉到抚摸、摇晃、碰撞、翻倒和跌落。",
          "**会保护自己：**在障碍物和桌边前停下，察觉自由落体，电量低时去睡觉。",
          "**会学习：**在机器人上直接运行 Q-learning；每段经历都存进 SD 卡，睡觉时再回放（“做梦”）。",
          "**Nibbo Studio**（在 `docs/` 里）：分步接线、运行同一个大脑的 3D 模拟器、一键 USB 烧录、自检和实时视图，支持 17 种语言。"],
 build="动手做一台",
 build_t="零件约 45–55 美元（带价格的完整清单见[英文 README](../README.md#build-it) 和 Nibbo Studio 的“开始”页）。按照**接线**页一步步来，先读红色的安全提示：连接任何东西*之前*先把 MT3608 调到 5.0 V。",
 flash="烧录",
 flash_t="最简单：在电脑上用 Chrome 或 Edge 打开 Nibbo Studio → **烧录** → 接上一块板子 → 点它的按钮。编译好的镜像在 [`firmware/bin`](../firmware/bin)（地址 `0x0`）：",
 lic="许可证",
 lic_t="基于 **GNU AGPL-3.0** 的自由软件（[LICENSE](../LICENSE)）。眼睛动画移植自 [esp32-eyes](https://github.com/playfultechnology/esp32-eyes)（Alastair Aitchison / Playful Technology，基于 Luis Llamas 的作品）。详见 [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md)。",
 disc="Nibbo 是一个独立的业余项目，灵感来自 Anki 的 Cozmo 等桌面机器人。它与 Anki、Digital Dream Labs 或任何机器人厂商**均无关联**。商标归各自所有者所有。",
 trans="发现翻译错误？请在 [`i18n/zh.json`](../i18n/zh.json) 或本文件中修改并提交 pull request。"),
"hi": dict(
 tag="भावनाओं वाला एक छोटा डेस्क रोबोट, लगभग $50 में। यह आपको देखता है, सुनता है, लुका-छिपी खेलता है, सीखता है कि उसे क्या खुश करता है और रात में उसके सपने देखता है। न Wi-Fi, न क्लाउड, न ऐप।",
 try_="▶ अपने ब्राउज़र में 3D सिम्युलेटर आज़माएँ (हिन्दी में)",
 status="**स्थिति:** दोनों फ़र्मवेयर कंपाइल होते हैं और पूरा दिमाग सिम्युलेटर में चलता है। **पहले असली निर्माण चाहिए:** अगर आप एक बनाएँ, तो *Build report* issue खोलकर बताएँ क्या चला।",
 what="यह क्या करता है",
 bullets=["**भावनाएँ:** 18 भावनाएँ, OLED स्क्रीन पर आँखों के 19 एनिमेटेड भाव, मूड के साथ हिलता हाथ और हर बार अलग तुतलाती आवाज़।",
          "**देखता और सुनता है:** कैमरे से लोगों और हलचल को, लेज़र सेंसर से रुकावटों को पहचानता है; आवाज़ें, तालियाँ (दो ताली = \"आओ खेलें!\") और धमाके सुनता है।",
          "**स्पर्श महसूस करता है:** सहलाना, हिलाना, टक्कर, पलटना और गिरना।",
          "**अपना ध्यान रखता है:** रुकावटों और मेज़ के किनारों पर रुकता है, फ़्री-फ़ॉल पहचानता है और बैटरी कम होने पर सो जाता है।",
          "**सीखता है:** रोबोट पर ही Q-learning; हर अनुभव SD कार्ड में सहेजता है और सोते समय दोहराता है (\"सपने\")।",
          "**Nibbo Studio** (`docs/` में): चरण-दर-चरण वायरिंग, उसी दिमाग वाला 3D सिम्युलेटर, एक क्लिक में USB फ़्लैशिंग, स्व-परीक्षण और लाइव दृश्य, 17 भाषाओं में।"],
 build="इसे बनाएँ",
 build_t="पुर्ज़े लगभग $45–55 के (कीमतों के साथ पूरी सूची [अंग्रेज़ी README](../README.md#build-it) और Nibbo Studio के शुरुआत टैब में)। **वायरिंग** टैब को चरण-दर-चरण अपनाएँ और पहले लाल सुरक्षा निर्देश पढ़ें: कुछ भी जोड़ने *से पहले* MT3608 को 5.0 V पर सेट करें।",
 flash="इसे फ़्लैश करें",
 flash_t="सबसे आसान: कंप्यूटर पर Chrome या Edge में Nibbo Studio खोलें → **फ़्लैश** → बोर्ड जोड़ें → उसका बटन दबाएँ। तैयार इमेज [`firmware/bin`](../firmware/bin) में हैं (पता `0x0`):",
 lic="लाइसेंस",
 lic_t="**GNU AGPL-3.0** के तहत मुफ़्त सॉफ़्टवेयर ([LICENSE](../LICENSE))। आँखों के एनिमेशन [esp32-eyes](https://github.com/playfultechnology/esp32-eyes) से लिए गए हैं (Alastair Aitchison / Playful Technology, Luis Llamas के काम पर आधारित)। ज़्यादा जानकारी [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md) में।",
 disc="Nibbo एक स्वतंत्र शौकिया प्रोजेक्ट है जो Anki के Cozmo जैसे डेस्क रोबोट से प्रेरित है। यह Anki, Digital Dream Labs या किसी रोबोट निर्माता से **संबद्ध नहीं है**। ट्रेडमार्क उनके मालिकों के हैं।",
 trans="अनुवाद में गलती दिखी? उसे [`i18n/hi.json`](../i18n/hi.json) या इस फ़ाइल में ठीक करके pull request भेजें।"),
"ar": dict(
 tag="روبوت مكتب صغير له مشاعر، بتكلفة تقارب 50 دولارًا. يراك ويسمعك ويلعب الغميضة، ويتعلم ما يسعده ويحلم به ليلًا. بلا Wi-Fi ولا سحابة ولا تطبيق.",
 try_="▶ جرّب المحاكي ثلاثي الأبعاد في متصفحك (بالعربية)",
 status="**الحالة:** كلا البرنامجين الثابتين يُجمَّعان، والدماغ الكامل يعمل في المحاكي. **نبحث عن أول تجميعات حقيقية:** إذا صنعت واحدًا، افتح issue من نوع *Build report* وأخبرنا بما نجح.",
 what="ماذا يفعل",
 bullets=["**يشعر:** 18 شعورًا مع 19 تعبيرًا متحركًا للعينين على شاشة OLED، وذراع تتحرك مع مزاجه، وصوت ثرثار يختلف في كل مرة.",
          "**يرى ويسمع:** يجد الناس والحركة بالكاميرا، والعوائق بحساس ليزر؛ ويسمع الأصوات والتصفيق (تصفيقتان = \"تعال نلعب!\") والضجيج القوي.",
          "**يشعر باللمس:** المداعبة والهز والاصطدام والانقلاب والسقوط.",
          "**يحمي نفسه:** يتوقف قبل العوائق وعند حواف الطاولة، ويلاحظ السقوط الحر، وينام عندما تضعف البطارية.",
          "**يتعلم:** خوارزمية Q-learning على الروبوت نفسه؛ يحفظ كل تجربة على بطاقة SD ويعيدها أثناء النوم (\"يحلم\").",
          "**Nibbo Studio** (في `docs/`): توصيل خطوة بخطوة، ومحاكٍ ثلاثي الأبعاد بنفس الدماغ، وبرمجة USB بنقرة، وفحص ذاتي، وعرض مباشر، بـ 17 لغة."],
 build="اصنعه",
 build_t="القطع بنحو 45–55 دولارًا (القائمة الكاملة بالأسعار في [README الإنجليزي](../README.md#build-it) وفي تبويب البداية في Nibbo Studio). اتبع تبويب **التوصيل** خطوة بخطوة، واقرأ ملاحظات السلامة الحمراء أولًا: اضبط MT3608 على 5.0 V *قبل* توصيل أي شيء.",
 flash="برمجه",
 flash_t="الأسهل: افتح Nibbo Studio في Chrome أو Edge على حاسوب ← **البرمجة** ← وصّل لوحة ← انقر زرها. الصور الجاهزة موجودة في [`firmware/bin`](../firmware/bin) (العنوان `0x0`):",
 lic="الترخيص",
 lic_t="برنامج حر بموجب **GNU AGPL-3.0** ([LICENSE](../LICENSE)). رسوم العيون منقولة من [esp32-eyes](https://github.com/playfultechnology/esp32-eyes) (Alastair Aitchison / Playful Technology، استنادًا إلى Luis Llamas). المزيد في [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md).",
 disc="Nibbo مشروع هواة مستقل مستوحى من روبوتات المكتب مثل Cozmo من Anki. وهو **غير تابع** لـ Anki أو Digital Dream Labs أو أي شركة روبوتات. العلامات التجارية ملك لأصحابها.",
 trans="وجدت خطأ في الترجمة؟ صحّحه في [`i18n/ar.json`](../i18n/ar.json) أو في هذا الملف وأرسل pull request."),
"ur": dict(
 tag="جذبات والا ایک چھوٹا ڈیسک روبوٹ، تقریباً 50 ڈالر میں۔ یہ آپ کو دیکھتا ہے، سنتا ہے، آنکھ مچولی کھیلتا ہے، سیکھتا ہے کہ اسے کیا خوش کرتا ہے اور رات کو اس کے خواب دیکھتا ہے۔ نہ Wi-Fi، نہ کلاؤڈ، نہ ایپ۔",
 try_="▶ اپنے براؤزر میں 3D سمیولیٹر آزمائیں (اردو میں)",
 status="**حالت:** دونوں فرم ویئر کمپائل ہوتے ہیں اور پورا دماغ سمیولیٹر میں چلتا ہے۔ **پہلی اصلی تعمیرات درکار ہیں:** اگر آپ ایک بنائیں تو *Build report* issue کھول کر بتائیں کیا چلا۔",
 what="یہ کیا کرتا ہے",
 bullets=["**محسوس کرتا ہے:** 18 جذبات، OLED اسکرین پر آنکھوں کے 19 متحرک تاثرات، موڈ کے ساتھ ہلتا بازو اور ہر بار مختلف توتلی آواز۔",
          "**دیکھتا اور سنتا ہے:** کیمرے سے لوگوں اور حرکت کو، لیزر سینسر سے رکاوٹوں کو پہچانتا ہے؛ آوازیں، تالیاں (دو تالیاں = \"آؤ کھیلیں!\") اور دھماکے سنتا ہے۔",
          "**لمس محسوس کرتا ہے:** سہلانا، ہلانا، ٹکر، الٹنا اور گرنا۔",
          "**اپنا خیال رکھتا ہے:** رکاوٹوں اور میز کے کناروں پر رکتا ہے، آزاد گراوٹ پہچانتا ہے اور بیٹری کم ہونے پر سو جاتا ہے۔",
          "**سیکھتا ہے:** روبوٹ پر ہی Q-learning؛ ہر تجربہ SD کارڈ میں محفوظ کرتا ہے اور سوتے ہوئے دہراتا ہے (\"خواب\")۔",
          "**Nibbo Studio** (`docs/` میں): مرحلہ وار وائرنگ، اسی دماغ والا 3D سمیولیٹر، ایک کلک میں USB فلیشنگ، خود ٹیسٹ اور لائیو منظر، 17 زبانوں میں۔"],
 build="اسے بنائیں",
 build_t="پرزے تقریباً 45–55 ڈالر کے (قیمتوں کے ساتھ مکمل فہرست [انگریزی README](../README.md#build-it) اور Nibbo Studio کے آغاز ٹیب میں)۔ **وائرنگ** ٹیب کو مرحلہ وار اپنائیں اور پہلے سرخ حفاظتی ہدایات پڑھیں: کچھ بھی جوڑنے *سے پہلے* MT3608 کو 5.0 V پر سیٹ کریں۔",
 flash="اسے فلیش کریں",
 flash_t="سب سے آسان: کمپیوٹر پر Chrome یا Edge میں Nibbo Studio کھولیں ← **فلیش** ← بورڈ لگائیں ← اس کا بٹن دبائیں۔ تیار امیجز [`firmware/bin`](../firmware/bin) میں ہیں (پتہ `0x0`):",
 lic="لائسنس",
 lic_t="**GNU AGPL-3.0** کے تحت مفت سافٹ ویئر ([LICENSE](../LICENSE))۔ آنکھوں کی اینیمیشن [esp32-eyes](https://github.com/playfultechnology/esp32-eyes) سے لی گئی ہے (Alastair Aitchison / Playful Technology، Luis Llamas کے کام پر مبنی)۔ مزید [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md) میں۔",
 disc="Nibbo ایک آزاد شوقیہ منصوبہ ہے جو Anki کے Cozmo جیسے ڈیسک روبوٹس سے متاثر ہے۔ یہ Anki، Digital Dream Labs یا کسی بھی روبوٹ بنانے والی کمپنی سے **وابستہ نہیں** ہے۔ ٹریڈ مارکس ان کے مالکان کے ہیں۔",
 trans="ترجمے میں غلطی نظر آئی؟ اسے [`i18n/ur.json`](../i18n/ur.json) یا اس فائل میں درست کر کے pull request بھیجیں۔"),
"de": dict(
 tag="Ein kleiner Schreibtischroboter mit Gefühlen für etwa 50 $. Er sieht dich, hört dich, spielt Kuckuck, lernt, was ihn glücklich macht, und träumt nachts davon. Kein WLAN, keine Cloud, keine App.",
 try_="▶ Probiere den 3D-Simulator im Browser (auf Deutsch)",
 status="**Stand:** Beide Firmwares kompilieren, und das komplette Gehirn läuft im Simulator. **Erste echte Nachbauten gesucht:** Wenn du einen baust, eröffne ein *Build report*-Issue und erzähl, was funktioniert hat.",
 what="Was er kann",
 bullets=["**Fühlt:** 18 Gefühle mit 19 animierten Augenausdrücken auf einem OLED, ein Arm, der sich mit seiner Stimmung bewegt, und eine brabbelnde Stimme, die jedes Mal anders klingt.",
          "**Sieht und hört:** findet Menschen und Bewegung mit der Kamera, Hindernisse mit einem Lasersensor; hört Stimmen, Klatschen (doppelt klatschen = „komm spielen!“) und laute Geräusche.",
          "**Spürt Berührung:** Streicheln, Schütteln, Stöße, Umkippen und Fallen.",
          "**Passt auf sich auf:** stoppt vor Hindernissen und an Tischkanten, erkennt freien Fall und schläft, wenn der Akku schwach ist.",
          "**Lernt:** Q-Learning direkt auf dem Roboter; jede Erfahrung landet auf der SD-Karte und wird im Schlaf wiederholt („Träume“).",
          "**Nibbo Studio** (in `docs/`): Schritt-für-Schritt-Verkabelung, 3D-Simulator mit demselben Gehirn, USB-Flashen mit einem Klick, Selbsttest und Live-Ansicht, in 17 Sprachen."],
 build="Bau ihn",
 build_t="Teile für etwa 45–55 $ (vollständige Liste mit Preisen im [englischen README](../README.md#build-it) und im Start-Tab von Nibbo Studio). Folge dem Tab **Verkabelung** Schritt für Schritt und lies zuerst die roten Sicherheitshinweise: Stelle den MT3608 auf 5.0 V ein, *bevor* du irgendetwas anschließt.",
 flash="Flashen",
 flash_t="Am einfachsten: Öffne Nibbo Studio in Chrome oder Edge auf einem Computer → **Flashen** → Platine anschließen → ihren Knopf klicken. Fertige Images liegen in [`firmware/bin`](../firmware/bin) (Adresse `0x0`):",
 lic="Lizenz",
 lic_t="Freie Software unter der **GNU AGPL-3.0** ([LICENSE](../LICENSE)). Die Augenanimationen stammen aus [esp32-eyes](https://github.com/playfultechnology/esp32-eyes) (Alastair Aitchison / Playful Technology, nach Luis Llamas). Mehr in [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md).",
 disc="Nibbo ist ein unabhängiges Hobbyprojekt, inspiriert von Schreibtischrobotern wie Ankis Cozmo. Es steht **in keiner Verbindung** zu Anki, Digital Dream Labs oder einem anderen Roboterhersteller. Marken gehören ihren Inhabern.",
 trans="Übersetzungsfehler entdeckt? Korrigiere ihn in [`i18n/de.json`](../i18n/de.json) oder in dieser Datei und schick einen Pull Request."),
"tr": dict(
 tag="Duyguları olan küçük bir masa robotu, yaklaşık 50 $'a. Sizi görür, duyar, ce-ee oynar, onu neyin mutlu ettiğini öğrenir ve geceleri rüyasında görür. Wi-Fi yok, bulut yok, uygulama yok.",
 try_="▶ 3D simülatörü tarayıcınızda deneyin (Türkçe)",
 status="**Durum:** İki yazılım da derleniyor ve beynin tamamı simülatörde çalışıyor. **İlk gerçek yapımlar aranıyor:** bir tane yaparsanız *Build report* issue'su açıp nelerin çalıştığını anlatın.",
 what="Neler yapar",
 bullets=["**Hisseder:** 18 duygu, OLED ekranda 19 animasyonlu göz ifadesi, ruh hâliyle hareket eden bir kol ve her seferinde farklı gevezelik eden bir ses.",
          "**Görür ve duyar:** kamerasıyla insanları ve hareketi, lazer sensörüyle engelleri bulur; sesleri, alkışları (çift alkış = \"gel oynayalım!\") ve yüksek sesleri duyar.",
          "**Dokunmayı hisseder:** okşanma, sallanma, çarpma, devrilme ve düşme.",
          "**Kendini korur:** engellerin önünde ve masa kenarlarında durur, serbest düşüşü fark eder, pil azalınca uyur.",
          "**Öğrenir:** doğrudan robotta Q-öğrenme; her deneyimi SD karta kaydeder ve uyurken tekrar oynatır (\"rüya\").",
          "**Nibbo Studio** (`docs/` içinde): adım adım kablolama, aynı beyinle 3D simülatör, tek tıkla USB yükleme, öz test ve canlı görünüm, 17 dilde."],
 build="Yapın",
 build_t="Parçalar yaklaşık 45–55 $ (fiyatlı tam liste [İngilizce README](../README.md#build-it) ve Nibbo Studio'nun Başlangıç sekmesinde). **Kablolama** sekmesini adım adım izleyin ve önce kırmızı güvenlik notlarını okuyun: herhangi bir şey bağlamadan *önce* MT3608'i 5.0 V'a ayarlayın.",
 flash="Yükleyin",
 flash_t="En kolayı: Nibbo Studio'yu bir bilgisayarda Chrome veya Edge ile açın → **Yükle** → bir kart takın → düğmesine tıklayın. Hazır imajlar [`firmware/bin`](../firmware/bin) içinde (adres `0x0`):",
 lic="Lisans",
 lic_t="**GNU AGPL-3.0** altında özgür yazılım ([LICENSE](../LICENSE)). Göz animasyonları [esp32-eyes](https://github.com/playfultechnology/esp32-eyes) projesinden aktarıldı (Alastair Aitchison / Playful Technology, Luis Llamas'ın çalışmasına dayanır). Ayrıntılar [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md) içinde.",
 disc="Nibbo, Anki'nin Cozmo'su gibi masa robotlarından ilham alan bağımsız bir hobi projesidir. Anki, Digital Dream Labs veya herhangi bir robot üreticisiyle **bağlantılı değildir**. Markalar sahiplerine aittir.",
 trans="Çeviri hatası mı gördünüz? [`i18n/tr.json`](../i18n/tr.json) dosyasında veya bu dosyada düzeltip pull request gönderin."),
"ja": dict(
 tag="気持ちを持った小さなデスクロボット、約 50 ドル。あなたを見て、声を聞き、いないいないばあで遊び、何がうれしいかを学び、夜にはその夢を見ます。Wi-Fi もクラウドもアプリも不要。",
 try_="▶ ブラウザで 3D シミュレーターを試す（日本語）",
 status="**状況：**2 つのファームウェアはどちらもコンパイルでき、頭脳全体がシミュレーターで動きます。**実機での最初の製作者を募集中：**作ったら *Build report* の issue を立てて、何が動いたか教えてください。",
 what="できること",
 bullets=["**感じる：**18 の感情と、OLED に表示される 19 種類のアニメーションする目の表情、気分で動く腕、毎回ちがうおしゃべりな声。",
          "**見る・聞く：**カメラで人や動きを、レーザーセンサーで障害物を見つけ、声や拍手（2 回拍手 =「遊ぼう！」）、大きな音を聞きます。",
          "**触られるのを感じる：**なでる、揺らす、ぶつかる、倒れる、落ちる。",
          "**自分を守る：**障害物やテーブルの端で止まり、自由落下に気づき、バッテリーが減ると眠ります。",
          "**学ぶ：**ロボット上で直接 Q 学習。経験はすべて SD カードに保存し、眠っている間に思い返します（「夢」）。",
          "**Nibbo Studio**（`docs/` 内）：手順つき配線、同じ頭脳の 3D シミュレーター、ワンクリック USB 書き込み、自己診断、ライブ表示。17 言語対応。"],
 build="作ってみよう",
 build_t="部品代は約 45–55 ドル（価格つきの全リストは[英語の README](../README.md#build-it) と Nibbo Studio の「はじめに」タブにあります）。**配線**タブに沿って進め、まず赤い安全上の注意を読んでください：何かをつなぐ*前に* MT3608 を 5.0 V に合わせます。",
 flash="書き込む",
 flash_t="いちばん簡単なのは、パソコンの Chrome か Edge で Nibbo Studio を開く → **書き込み** → ボードをつなぐ → そのボタンを押す、です。ビルド済みイメージは [`firmware/bin`](../firmware/bin) にあります（アドレス `0x0`）：",
 lic="ライセンス",
 lic_t="**GNU AGPL-3.0** の自由ソフトウェアです（[LICENSE](../LICENSE)）。目のアニメーションは [esp32-eyes](https://github.com/playfultechnology/esp32-eyes)（Alastair Aitchison / Playful Technology、Luis Llamas の作品が元）から移植しています。詳しくは [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md)。",
 disc="Nibbo は Anki の Cozmo のようなデスクトップロボットに触発された独立した趣味のプロジェクトです。Anki、Digital Dream Labs、その他のロボットメーカーとは**一切関係ありません**。商標は各所有者に帰属します。",
 trans="翻訳のまちがいを見つけたら、[`i18n/ja.json`](../i18n/ja.json) かこのファイルを直してプルリクエストを送ってください。"),
"ko": dict(
 tag="감정이 있는 작은 데스크 로봇, 약 50달러. 당신을 보고, 듣고, 까꿍 놀이를 하고, 무엇이 자신을 기쁘게 하는지 배우며, 밤에는 그 꿈을 꿉니다. Wi-Fi도, 클라우드도, 앱도 없습니다.",
 try_="▶ 브라우저에서 3D 시뮬레이터 체험하기(한국어)",
 status="**현재 상태:** 두 펌웨어 모두 컴파일되고, 두뇌 전체가 시뮬레이터에서 돌아갑니다. **첫 실물 제작자를 찾습니다:** 만들었다면 *Build report* 이슈를 열어 무엇이 됐는지 알려 주세요.",
 what="할 수 있는 것",
 bullets=["**느낍니다:** 18가지 감정, OLED에 보이는 19가지 움직이는 눈 표정, 기분에 따라 움직이는 팔, 매번 다른 옹알이 목소리.",
          "**보고 듣습니다:** 카메라로 사람과 움직임을, 레이저 센서로 장애물을 찾고, 목소리, 박수(두 번 = \"놀자!\"), 큰 소리를 듣습니다.",
          "**촉감을 느낍니다:** 쓰다듬기, 흔들기, 부딪힘, 넘어짐, 떨어짐.",
          "**스스로를 지킵니다:** 장애물과 테이블 가장자리에서 멈추고, 자유 낙하를 알아채고, 배터리가 부족하면 잠듭니다.",
          "**배웁니다:** 로봇 안에서 직접 Q-러닝을 하고, 모든 경험을 SD 카드에 저장해 자는 동안 다시 떠올립니다(\"꿈\").",
          "**Nibbo Studio**(`docs/` 안): 단계별 배선, 같은 두뇌의 3D 시뮬레이터, 클릭 한 번 USB 굽기, 자가 진단, 라이브 화면을 17개 언어로."],
 build="만들어 보기",
 build_t="부품은 약 45–55달러입니다(가격이 포함된 전체 목록은 [영어 README](../README.md#build-it)와 Nibbo Studio의 시작 탭에 있습니다). **배선** 탭을 단계별로 따라 하되, 먼저 빨간 안전 안내를 읽으세요: 무엇이든 연결하기 *전에* MT3608을 5.0 V로 맞추세요.",
 flash="굽기",
 flash_t="가장 쉬운 방법: 컴퓨터의 Chrome 또는 Edge에서 Nibbo Studio를 열고 → **굽기** → 보드를 연결하고 → 해당 버튼을 누르세요. 미리 빌드된 이미지는 [`firmware/bin`](../firmware/bin)에 있습니다(주소 `0x0`):",
 lic="라이선스",
 lic_t="**GNU AGPL-3.0** 자유 소프트웨어입니다([LICENSE](../LICENSE)). 눈 애니메이션은 [esp32-eyes](https://github.com/playfultechnology/esp32-eyes)(Alastair Aitchison / Playful Technology, Luis Llamas의 작업 기반)에서 가져왔습니다. 자세한 내용은 [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md).",
 disc="Nibbo는 Anki의 Cozmo 같은 데스크 로봇에서 영감을 받은 독립 취미 프로젝트입니다. Anki, Digital Dream Labs 또는 어떤 로봇 제조사와도 **관련이 없습니다**. 상표는 각 소유자의 것입니다.",
 trans="번역 오류를 발견했나요? [`i18n/ko.json`](../i18n/ko.json)이나 이 파일에서 고친 뒤 풀 리퀘스트를 보내 주세요."),
"id": dict(
 tag="Robot meja kecil yang punya perasaan, sekitar $50. Ia melihatmu, mendengarmu, main cilukba, belajar apa yang membuatnya senang, dan memimpikannya di malam hari. Tanpa Wi-Fi, tanpa cloud, tanpa aplikasi.",
 try_="▶ Coba simulator 3D di browser-mu (Bahasa Indonesia)",
 status="**Status:** kedua firmware bisa dikompilasi dan seluruh otaknya berjalan di simulator. **Mencari rakitan sungguhan pertama:** kalau kamu merakit satu, buka issue *Build report* dan ceritakan apa yang berhasil.",
 what="Apa yang bisa dilakukannya",
 bullets=["**Merasa:** 18 perasaan dengan 19 ekspresi mata animasi di layar OLED, lengan yang bergerak sesuai suasana hati, dan suara celoteh yang berbeda setiap kali.",
          "**Melihat dan mendengar:** menemukan orang dan gerakan dengan kamera, rintangan dengan sensor laser; mendengar suara, tepuk tangan (tepuk dua kali = \"ayo main!\"), dan suara keras.",
          "**Merasakan sentuhan:** elusan, guncangan, benturan, terguling, dan jatuh.",
          "**Menjaga diri:** berhenti sebelum rintangan dan di tepi meja, menyadari jatuh bebas, dan tidur saat baterai lemah.",
          "**Belajar:** Q-learning langsung di robot; setiap pengalaman disimpan di kartu SD dan diulang saat tidur (\"bermimpi\").",
          "**Nibbo Studio** (di `docs/`): perkabelan langkah demi langkah, simulator 3D dengan otak yang sama, flashing USB sekali klik, tes mandiri, dan tampilan langsung, dalam 17 bahasa."],
 build="Rakit",
 build_t="Komponen sekitar $45–55 (daftar lengkap dengan harga ada di [README bahasa Inggris](../README.md#build-it) dan tab Mulai di Nibbo Studio). Ikuti tab **Perkabelan** langkah demi langkah dan baca dulu catatan keselamatan merah: setel MT3608 ke 5.0 V *sebelum* menyambungkan apa pun.",
 flash="Flash",
 flash_t="Paling mudah: buka Nibbo Studio di Chrome atau Edge di komputer → **Flash** → colokkan papan → klik tombolnya. Image siap pakai ada di [`firmware/bin`](../firmware/bin) (alamat `0x0`):",
 lic="Lisensi",
 lic_t="Perangkat lunak bebas di bawah **GNU AGPL-3.0** ([LICENSE](../LICENSE)). Animasi mata diporting dari [esp32-eyes](https://github.com/playfultechnology/esp32-eyes) (Alastair Aitchison / Playful Technology, berdasarkan karya Luis Llamas). Selengkapnya di [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md).",
 disc="Nibbo adalah proyek hobi independen yang terinspirasi robot meja seperti Cozmo dari Anki. Proyek ini **tidak berafiliasi** dengan Anki, Digital Dream Labs, atau pembuat robot mana pun. Merek dagang milik pemiliknya masing-masing.",
 trans="Menemukan kesalahan terjemahan? Perbaiki di [`i18n/id.json`](../i18n/id.json) atau di file ini lalu kirim pull request."),
"it": dict(
 tag="Un piccolo robot da scrivania con i sentimenti, per circa 50 $. Ti vede, ti sente, gioca a cucù, impara cosa lo rende felice e lo sogna di notte. Niente Wi-Fi, niente cloud, niente app.",
 try_="▶ Prova il simulatore 3D nel browser (in italiano)",
 status="**Stato:** entrambi i firmware compilano e il cervello completo gira nel simulatore. **Cerchiamo i primi montaggi reali:** se ne costruisci uno, apri un issue *Build report* e racconta cosa ha funzionato.",
 what="Cosa fa",
 bullets=["**Prova sentimenti:** 18 sentimenti con 19 espressioni degli occhi animate su un OLED, un braccio che si muove con il suo umore e una voce che balbetta, diversa ogni volta.",
          "**Vede e sente:** trova persone e movimento con la fotocamera, ostacoli con un sensore laser; sente voci, applausi (doppio applauso = \"vieni a giocare!\") e rumori forti.",
          "**Sente il tocco:** carezze, scosse, urti, ribaltamenti e cadute.",
          "**Si protegge:** si ferma davanti agli ostacoli e ai bordi del tavolo, nota la caduta libera e dorme quando la batteria è scarica.",
          "**Impara:** Q-learning direttamente sul robot; salva ogni esperienza sulla scheda SD e la ripassa mentre dorme (\"sogna\").",
          "**Nibbo Studio** (in `docs/`): cablaggio passo per passo, simulatore 3D con lo stesso cervello, programmazione USB con un clic, autotest e vista live, in 17 lingue."],
 build="Costruiscilo",
 build_t="Componenti per circa 45–55 $ (lista completa con prezzi nel [README in inglese](../README.md#build-it) e nella scheda Inizio di Nibbo Studio). Segui la scheda **Cablaggio** passo per passo e leggi prima le note di sicurezza in rosso: regola il MT3608 a 5.0 V *prima* di collegare qualsiasi cosa.",
 flash="Programmalo",
 flash_t="La via più semplice: apri Nibbo Studio in Chrome o Edge su un computer → **Programma** → collega una scheda → clicca il suo pulsante. Le immagini già compilate sono in [`firmware/bin`](../firmware/bin) (indirizzo `0x0`):",
 lic="Licenza",
 lic_t="Software libero sotto **GNU AGPL-3.0** ([LICENSE](../LICENSE)). Le animazioni degli occhi provengono da [esp32-eyes](https://github.com/playfultechnology/esp32-eyes) (Alastair Aitchison / Playful Technology, basato su Luis Llamas). Dettagli in [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md).",
 disc="Nibbo è un progetto amatoriale indipendente ispirato a robot da scrivania come Cozmo di Anki. **Non è affiliato** con Anki, Digital Dream Labs o qualsiasi produttore di robot. I marchi appartengono ai rispettivi proprietari.",
 trans="Hai trovato un errore di traduzione? Correggilo in [`i18n/it.json`](../i18n/it.json) o in questo file e invia una pull request."),
"vi": dict(
 tag="Một robot để bàn nhỏ có cảm xúc, khoảng 50 $. Nó nhìn thấy bạn, nghe bạn, chơi ú òa, học điều gì làm nó vui và mơ về điều đó vào ban đêm. Không Wi-Fi, không đám mây, không ứng dụng.",
 try_="▶ Thử trình mô phỏng 3D ngay trong trình duyệt (tiếng Việt)",
 status="**Tình trạng:** cả hai firmware đều biên dịch được và toàn bộ bộ não chạy trong trình mô phỏng. **Đang tìm những bản lắp ráp thật đầu tiên:** nếu bạn làm một con, hãy mở issue *Build report* và kể điều gì chạy được.",
 what="Nó làm được gì",
 bullets=["**Có cảm xúc:** 18 cảm xúc với 19 biểu cảm mắt chuyển động trên màn OLED, cánh tay cử động theo tâm trạng và giọng bập bẹ mỗi lần một khác.",
          "**Nhìn và nghe:** tìm người và chuyển động bằng camera, vật cản bằng cảm biến laser; nghe giọng nói, tiếng vỗ tay (vỗ hai lần = \"lại chơi nào!\") và tiếng động lớn.",
          "**Cảm nhận chạm:** vuốt ve, rung lắc, va chạm, bị lật và rơi.",
          "**Tự bảo vệ:** dừng trước vật cản và mép bàn, nhận ra khi rơi tự do, và đi ngủ khi pin yếu.",
          "**Học:** Q-learning ngay trên robot; lưu mọi trải nghiệm vào thẻ SD và ôn lại khi ngủ (\"mơ\").",
          "**Nibbo Studio** (trong `docs/`): đi dây từng bước, trình mô phỏng 3D cùng bộ não, nạp USB một cú bấm, tự kiểm tra và xem trực tiếp, bằng 17 ngôn ngữ."],
 build="Tự làm",
 build_t="Linh kiện khoảng 45–55 $ (danh sách đầy đủ kèm giá ở [README tiếng Anh](../README.md#build-it) và thẻ Bắt đầu của Nibbo Studio). Làm theo thẻ **Đi dây** từng bước và đọc trước các lưu ý an toàn màu đỏ: chỉnh MT3608 về 5.0 V *trước khi* nối bất cứ thứ gì.",
 flash="Nạp chương trình",
 flash_t="Dễ nhất: mở Nibbo Studio bằng Chrome hoặc Edge trên máy tính → **Nạp** → cắm một bo mạch → bấm nút của nó. Các bản dựng sẵn nằm trong [`firmware/bin`](../firmware/bin) (địa chỉ `0x0`):",
 lic="Giấy phép",
 lic_t="Phần mềm tự do theo **GNU AGPL-3.0** ([LICENSE](../LICENSE)). Hoạt ảnh mắt được chuyển từ [esp32-eyes](https://github.com/playfultechnology/esp32-eyes) (Alastair Aitchison / Playful Technology, dựa trên Luis Llamas). Chi tiết trong [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md).",
 disc="Nibbo là một dự án sở thích độc lập lấy cảm hứng từ các robot để bàn như Cozmo của Anki. Dự án **không liên kết** với Anki, Digital Dream Labs hay bất kỳ hãng robot nào. Các nhãn hiệu thuộc về chủ sở hữu của chúng.",
 trans="Thấy lỗi dịch? Hãy sửa trong [`i18n/vi.json`](../i18n/vi.json) hoặc trong tệp này rồi gửi pull request."),
"bn": dict(
 tag="অনুভূতিওয়ালা একটি ছোট ডেস্ক রোবট, প্রায় 50 ডলারে। এটি আপনাকে দেখে, শোনে, লুকোচুরি খেলে, শেখে কী তাকে খুশি করে, আর রাতে তার স্বপ্ন দেখে। Wi-Fi নেই, ক্লাউড নেই, অ্যাপ নেই।",
 try_="▶ ব্রাউজারে 3D সিমুলেটর চালিয়ে দেখুন (বাংলায়)",
 status="**অবস্থা:** দুটি ফার্মওয়্যারই কম্পাইল হয় আর পুরো মস্তিষ্ক সিমুলেটরে চলে। **প্রথম আসল নির্মাতাদের খুঁজছি:** একটি বানালে *Build report* issue খুলে জানান কী কাজ করল।",
 what="এটি কী করে",
 bullets=["**অনুভব করে:** 18টি অনুভূতি, OLED পর্দায় চোখের 19টি চলমান অভিব্যক্তি, মেজাজের সঙ্গে নড়া হাত, আর প্রতিবার আলাদা আধো আধো কণ্ঠ।",
          "**দেখে আর শোনে:** ক্যামেরা দিয়ে মানুষ আর নড়াচড়া, লেজার সেন্সর দিয়ে বাধা খুঁজে পায়; কথা, হাততালি (দুবার হাততালি = \"এসো খেলি!\") আর জোরে শব্দ শোনে।",
          "**ছোঁয়া টের পায়:** আদর, ঝাঁকুনি, ধাক্কা, উল্টে পড়া আর পড়ে যাওয়া।",
          "**নিজেকে সামলায়:** বাধা আর টেবিলের কিনারায় থামে, মুক্ত পতন টের পায়, আর ব্যাটারি কমলে ঘুমিয়ে পড়ে।",
          "**শেখে:** রোবটের ভেতরেই Q-লার্নিং; প্রতিটি অভিজ্ঞতা SD কার্ডে রাখে আর ঘুমের মধ্যে আবার ঝালিয়ে নেয় (\"স্বপ্ন\")।",
          "**Nibbo Studio** (`docs/`-এ): ধাপে ধাপে ওয়্যারিং, একই মস্তিষ্কের 3D সিমুলেটর, এক ক্লিকে USB ফ্ল্যাশ, স্ব-পরীক্ষা আর লাইভ দৃশ্য, 17টি ভাষায়।"],
 build="বানিয়ে ফেলুন",
 build_t="যন্ত্রাংশ প্রায় 45–55 ডলার (দামসহ পুরো তালিকা [ইংরেজি README](../README.md#build-it)-তে আর Nibbo Studio-র শুরু ট্যাবে)। **ওয়্যারিং** ট্যাব ধাপে ধাপে অনুসরণ করুন আর আগে লাল নিরাপত্তা নির্দেশনা পড়ুন: কিছু জোড়ার *আগে* MT3608-কে 5.0 V-এ সেট করুন।",
 flash="ফ্ল্যাশ করুন",
 flash_t="সবচেয়ে সহজ: কম্পিউটারে Chrome বা Edge-এ Nibbo Studio খুলুন → **ফ্ল্যাশ** → একটি বোর্ড লাগান → তার বোতামে ক্লিক করুন। তৈরি ইমেজগুলো আছে [`firmware/bin`](../firmware/bin)-এ (ঠিকানা `0x0`):",
 lic="লাইসেন্স",
 lic_t="**GNU AGPL-3.0**-এর অধীনে মুক্ত সফটওয়্যার ([LICENSE](../LICENSE))। চোখের অ্যানিমেশন [esp32-eyes](https://github.com/playfultechnology/esp32-eyes) থেকে নেওয়া (Alastair Aitchison / Playful Technology, Luis Llamas-এর কাজের ভিত্তিতে)। বিস্তারিত [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md)-এ।",
 disc="Nibbo একটি স্বাধীন শখের প্রকল্প, যা Anki-র Cozmo-র মতো ডেস্ক রোবট থেকে অনুপ্রাণিত। এটি Anki, Digital Dream Labs বা কোনো রোবট নির্মাতার সঙ্গে **যুক্ত নয়**। ট্রেডমার্ক তাদের মালিকদের।",
 trans="অনুবাদে ভুল পেয়েছেন? [`i18n/bn.json`](../i18n/bn.json) বা এই ফাইলে ঠিক করে pull request পাঠান।"),
}

FLASH_CMDS = """```bash
esptool.py --chip esp32s3 write_flash 0x0 firmware/bin/nibbo-brain-merged.bin
esptool.py --chip esp32c3 write_flash 0x0 firmware/bin/nibbo-motors-merged.bin
```"""

out = ROOT / "translations"
out.mkdir(exist_ok=True)
for code, t in T.items():
    bar = " · ".join(f"<b>{n}</b>" if c == code else f'<a href="{p}">{n}</a>' for c, n, p in NAMES)
    d = ' dir="rtl"' if code in RTL else ""
    body = f"""<p align="center">{bar}</p>

<p align="center"><img src="../media/logo.svg" alt="Nibbo" width="520"></p>

<div{d}>

<p align="center"><b>{t['tag']}</b></p>

<p align="center"><a href="{SITE}?lang={code}"><b>{t['try_']}</b></a></p>

<p align="center"><img src="../media/simulator.jpg" alt="Nibbo Studio" width="640"></p>

> {t['status']}

## {t['what']}

""" + "\n".join(f"- {b}" for b in t["bullets"]) + f"""

## {t['build']}

{t['build_t']}

## {t['flash']}

{t['flash_t']}

</div>

{FLASH_CMDS}

<div{d}>

## {t['lic']}

{t['lic_t']}

{t['disc']}

{t['trans']}

</div>
"""
    (out / f"README.{code}.md").write_text(body, encoding="utf-8")
    print("wrote", f"translations/README.{code}.md")

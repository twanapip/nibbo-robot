#!/usr/bin/env python3
"""Write translations/README.<code>.md from the texts below (one shared layout)."""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://twanapip.github.io/nibbo-robot/"
NAMES = [("en", "English", "../README.md"), ("es", "Español", "README.es.md"), ("pt", "Português", "README.pt.md"),
         ("fr", "Français", "README.fr.md"), ("ru", "Русский", "README.ru.md"), ("zh", "中文", "README.zh.md"),
         ("hi", "हिन्दी", "README.hi.md"), ("ar", "العربية", "README.ar.md"), ("ur", "اردو", "README.ur.md")]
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
          "**Nibbo Studio** (en `docs/`): cableado paso a paso, simulador 3D con el mismo cerebro, grabación USB con un clic, autoprueba y vista en vivo, en 9 idiomas."],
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
          "**Nibbo Studio** (em `docs/`): fiação passo a passo, simulador 3D com o mesmo cérebro, gravação USB com um clique, autoteste e visão ao vivo, em 9 idiomas."],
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
          "**Nibbo Studio** (dans `docs/`) : câblage pas à pas, simulateur 3D avec le même cerveau, flashage USB en un clic, autotest et vue en direct, en 9 langues."],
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
          "**Nibbo Studio** (в `docs/`): пошаговое подключение, 3D-симулятор с тем же мозгом, прошивка по USB в один клик, самопроверка и онлайн-просмотр, на 9 языках."],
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
          "**Nibbo Studio**（在 `docs/` 里）：分步接线、运行同一个大脑的 3D 模拟器、一键 USB 烧录、自检和实时视图，支持 9 种语言。"],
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
          "**Nibbo Studio** (`docs/` में): चरण-दर-चरण वायरिंग, उसी दिमाग वाला 3D सिम्युलेटर, एक क्लिक में USB फ़्लैशिंग, स्व-परीक्षण और लाइव दृश्य, 9 भाषाओं में।"],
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
          "**Nibbo Studio** (في `docs/`): توصيل خطوة بخطوة، ومحاكٍ ثلاثي الأبعاد بنفس الدماغ، وبرمجة USB بنقرة، وفحص ذاتي، وعرض مباشر، بـ 9 لغات."],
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
          "**Nibbo Studio** (`docs/` میں): مرحلہ وار وائرنگ، اسی دماغ والا 3D سمیولیٹر، ایک کلک میں USB فلیشنگ، خود ٹیسٹ اور لائیو منظر، 9 زبانوں میں۔"],
 build="اسے بنائیں",
 build_t="پرزے تقریباً 45–55 ڈالر کے (قیمتوں کے ساتھ مکمل فہرست [انگریزی README](../README.md#build-it) اور Nibbo Studio کے آغاز ٹیب میں)۔ **وائرنگ** ٹیب کو مرحلہ وار اپنائیں اور پہلے سرخ حفاظتی ہدایات پڑھیں: کچھ بھی جوڑنے *سے پہلے* MT3608 کو 5.0 V پر سیٹ کریں۔",
 flash="اسے فلیش کریں",
 flash_t="سب سے آسان: کمپیوٹر پر Chrome یا Edge میں Nibbo Studio کھولیں ← **فلیش** ← بورڈ لگائیں ← اس کا بٹن دبائیں۔ تیار امیجز [`firmware/bin`](../firmware/bin) میں ہیں (پتہ `0x0`):",
 lic="لائسنس",
 lic_t="**GNU AGPL-3.0** کے تحت مفت سافٹ ویئر ([LICENSE](../LICENSE))۔ آنکھوں کی اینیمیشن [esp32-eyes](https://github.com/playfultechnology/esp32-eyes) سے لی گئی ہے (Alastair Aitchison / Playful Technology، Luis Llamas کے کام پر مبنی)۔ مزید [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md) میں۔",
 disc="Nibbo ایک آزاد شوقیہ منصوبہ ہے جو Anki کے Cozmo جیسے ڈیسک روبوٹس سے متاثر ہے۔ یہ Anki، Digital Dream Labs یا کسی بھی روبوٹ بنانے والی کمپنی سے **وابستہ نہیں** ہے۔ ٹریڈ مارکس ان کے مالکان کے ہیں۔",
 trans="ترجمے میں غلطی نظر آئی؟ اسے [`i18n/ur.json`](../i18n/ur.json) یا اس فائل میں درست کر کے pull request بھیجیں۔"),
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

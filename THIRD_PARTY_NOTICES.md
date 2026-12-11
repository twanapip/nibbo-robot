# Third-party notices

Nibbo as a whole is licensed under the GNU AGPL-3.0 (see `LICENSE`). It contains or is derived from the
following third-party work, which keeps its own license.

## esp32-eyes / ESP32_Faces (eye animations)

The eye shapes, presets and drawing algorithm in `firmware/nibbo_brain/nibbo_brain.ino` (`PRESETS`, `EXPRS`,
`drawEyeShape`, `eyeCorner`) and the JavaScript port in `docs/index.html` (`EYE_PRESETS`, `EXPRS`,
`drawEyeShape`) are ported from:

- **esp32-eyes**, Copyright (c) 2023 Alastair Aitchison, Playful Technology: https://github.com/playfultechnology/esp32-eyes
- **ESP32_Faces**, Copyright (c) 2020 Luis Llamas (www.luisllamas.es): https://github.com/luisllamasbinaburo/ESP32_Faces

Licensed under the GNU Affero General Public License v3.0 (source headers; the repository LICENSE file is GPL-3.0).
Nibbo is distributed under AGPL-3.0, which satisfies both.

## three.js r147 (3D simulator, embedded in `docs/index.html`)

MIT License

Copyright © 2010-2022 three.js authors

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated
documentation files (the "Software"), to deal in the Software without restriction, including without limitation the
rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit
persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the
Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE
WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR
COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR
OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

## esptool-js (browser USB flasher, embedded in `docs/index.html`)

Copyright Espressif Systems. Licensed under the Apache License, Version 2.0:
https://github.com/espressif/esptool-js and https://www.apache.org/licenses/LICENSE-2.0

The flasher stub images it carries come from Espressif's esptool (GPL-2.0-or-later): https://github.com/espressif/esptool

## pako 2.1.0 (compression used by esptool-js, embedded in `docs/index.html`)

(MIT AND Zlib). Copyright (C) 2014-2017 by Vitaly Puzrin and Andrei Tuputcyn; zlib Copyright (C) 1995-2013
Jean-loup Gailly and Mark Adler. https://github.com/nodeca/pako

MIT License: Permission is hereby granted, free of charge, to any person obtaining a copy of this software and
associated documentation files (the "Software"), to deal in the Software without restriction, including without
limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software,
and to permit persons to whom the Software is furnished to do so, subject to the following conditions: The above
copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.
THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND.

Zlib License: This software is provided 'as-is', without any express or implied warranty. Permission is granted to
anyone to use this software for any purpose, including commercial applications, and to alter it and redistribute it
freely, subject to the following restrictions: 1. The origin of this software must not be misrepresented. 2. Altered
source versions must be plainly marked as such. 3. This notice may not be removed or altered from any source
distribution.

## Libraries used when building the firmware (not included in this repository)

- Arduino-ESP32 core (Espressif, LGPL-2.1 / Apache-2.0)
- Adafruit SSD1306 and Adafruit GFX (BSD license)
- VL53L0X by Pololu (see its repository for license terms)

The prebuilt images in `firmware/bin` are compiled with these libraries linked in.

# Contributing to Nibbo

Thanks for helping! Nibbo is young: the firmware compiles and the brain runs in the simulator, and the first hardware
builds are happening now. The most useful things right now:

1. **Build reports.** Built one? Open an issue with the *Build report* template: what worked, what the self-test said,
   photos or a short video.
2. **A 3D-printable body** (STEP + STL) that fits the parts list.
3. **New expressions and voices.** Eye presets are in `PRESETS`/`EXPRS` (firmware) and `EYE_PRESETS`/`EXPRS`
   (`docs/index.html`). Voices are the `V_*` table (firmware) and `VOICE` (web).
4. **Rear cliff sensors** so it can't back off a table.
5. **Translations.** The site's text is in `i18n/`: `strings.json` is the English master list, and each
   `<code>.json` is the same list translated, in the same order. Fix a language or add one (also add it to `LANGS`
   in `docs/index.html`), then run `python3 tools/embed_i18n.py`. It checks that tags, `{placeholders}` and numbers
   match the English and embeds everything into the page. Translated READMEs are in `translations/`.
6. **Better person detection** (e.g. ESP-WHO face detection) to replace the skin-colour finder.

## One rule: keep the robot and the simulator in sync

The simulator in `docs/index.html` (between `// SIM-CORE-START` and `// SIM-CORE-END`) is a 1:1 port of the brain in
`firmware/nibbo_brain/nibbo_brain.ino`: same states, rewards, mood, feelings, arm motions and eye presets. If you change
one, change the other in the same pull request, and say in the PR how you tested it (simulator, hardware or both).

## Building

- Firmware: `cd firmware/nibbo_brain && pio run` and `cd firmware/nibbo_motors && pio run`
- If you change firmware, rebuild the merged images in `firmware/bin` and the base64 copies embedded in
  `docs/index.html` (`<script id="bin-brain">` / `<script id="bin-motors">`), or say in the PR that they still need
  updating.

By contributing you agree your work is licensed under the AGPL-3.0, like the rest of the project.

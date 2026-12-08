# Waveshare 5B test channel

This fork follows [Tessera by Max Gramser](https://github.com/MaxGramser/homeassistant_espscreen).
The original project provides Tessera's firmware, editor and Screen Manager. This channel adds the Waveshare ESP32-S3-Touch-LCD-5B profile and preserves its tested hardware adjustments.

## Current base

- Screen Manager: **0.4.116-5b.1**, based on upstream dev commit `040588e9f58e6a3f02f84dc97984d38c7dc0f27a`.
- Firmware: **0.73.0**.
- Channel: [`test/waveshare5b-tessera`](https://github.com/rockbaer2007/homeassistant_espscreen/tree/test/waveshare5b-tessera).
- ESPHome build version: **2026.11.1**, as pinned by upstream.

The 5B keeps its 1024 x 600 display, capacitive touch, 16 MB flash, CH422G backlight handling, zero-brightness standby, protected alert behaviour and 50% LVGL buffer. It remains a test profile, not an upstream-supported board.

## Package sources

New 5B installation YAML selects this fork and `test/waveshare5b-tessera`. Its package, external components and fonts all use the same source. Other board types retain their upstream source and channel selection.

Existing screen YAML, API keys, Wi-Fi secrets, local overrides and saved editor data are not migrated or replaced by this source update. A 5B profile previously using `refs/pull/421/head` continues to use that old source until explicitly changed. To opt in, back up that profile and change its display package URL to `https://github.com/rockbaer2007/homeassistant_espscreen`, its `ref` to `test/waveshare5b-tessera`, and its `GITHUB_REF` substitution to the same branch. Retain all other values and local includes.

Updating Screen Manager does not itself flash a physical display. Local/source and generated-preview checks cannot replace a physical 5B firmware test.

## Source update checks

The update passes 40 scoped Python tests on Linux for package sources, board metadata and channel handling, plus entry/catalogue generation checks and ESPHome configuration validation. Locally, 21 focused tests pass and ESPHome 2026.11.1 successfully generates the 5B firmware's C++ sources. These checks use synthetic credentials and do not connect to Home Assistant or flash hardware.

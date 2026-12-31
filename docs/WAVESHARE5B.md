# Waveshare 5B test channel

This fork follows [Tessera by Max Gramser](https://github.com/MaxGramser/homeassistant_espscreen).
The original project provides Tessera's firmware, editor and Screen Manager. This channel adds the Waveshare ESP32-S3-Touch-LCD-5B profile and preserves its tested hardware adjustments.

## Current base

- Screen Manager: **0.4.140-5b.1**, based on upstream stable `main` commit `240874417` and the upstream 0.4.140 release.
- Firmware: **0.88.0**.
- Channel: [`test/waveshare5b-tessera`](https://github.com/rockbaer2007/homeassistant_espscreen/tree/test/waveshare5b-tessera).
- ESPHome build version: **2026.11.1**, as pinned by upstream.

The 5B keeps its 1024 x 600 display, capacitive touch, 16 MB flash, CH422G backlight handling, zero-brightness standby, protected alert behaviour and 50% LVGL buffer. It remains a test profile, not an upstream-supported board.

Upstream 0.4.140 and the current development branch still list only the different 800 x 480 Waveshare 5-inch model. The 5B contribution, [pull request 421](https://github.com/MaxGramser/homeassistant_espscreen/pull/421), remains open. Continue using this fork for the 5B.

## Changes since 0.4.138

- The new Dock shows page icons and names. On a lit screen larger than four inches it can stay visible below the tiles; it remains optional. Page buttons, Dock or no bottom navigation share one setting.
- Pages receive an icon from their name or contents, which can be changed in the editor. The Dock's active-page mark follows swipes, automatic page changes and automations correctly in 0.4.140.
- The editor groups settings into clearer cards and fixes quick preview clicks and switching to another screen from a settings section.
- Community Boards have their own tab beside Plugins. This does not turn the fork's 5B profile into an officially tested upstream board.
- The console reacts immediately to media, light and vacuum controls, and short animations follow the panel's refresh pace more evenly.
- Optional quick-start editions with voice assistant and tap sound are available for Guition 10.1 and reTerminal D1001; this is not a prebuilt 5B edition.

## Package sources

New 5B installation YAML selects this fork and `test/waveshare5b-tessera`. Its package, external components and fonts all use the same source. Other board types retain their upstream source and channel selection.

The upstream app now separates installation YAML and profile metadata into `core/installation.py` and `firmware/profile_yaml.py`. The fork's 5B source selection and recognition follow those modules. A recognised existing 5B profile keeps its source, secrets, comments and local includes; it is not rewritten as an upstream board.

Existing screen YAML, API keys, Wi-Fi secrets, local overrides and saved editor data are not migrated or replaced by this source update. A 5B profile previously using `refs/pull/421/head` continues to use that old source until explicitly changed. To opt in, back up that profile and change its display package URL to `https://github.com/rockbaer2007/homeassistant_espscreen`, its `ref` to `test/waveshare5b-tessera`, and its `GITHUB_REF` substitution to the same branch. Retain all other values and local includes.

Updating Screen Manager does not itself flash a physical display. Local/source and generated-preview checks cannot replace a physical 5B firmware test.

## Source update checks

The channel checks cover package sources, board metadata, channel handling, Community Boards, page icons, Dock layout, generated entries and ESPHome configuration with synthetic credentials. The editor tests also check the committed firmware preview, including 5B geometry in both orientations. These source checks do not connect to Home Assistant or flash hardware. A physical firmware test is still required before treating a new upstream base as hardware-verified.

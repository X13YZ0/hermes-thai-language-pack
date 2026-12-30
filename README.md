![Thai Language Pack for Hermes Agent](docs/images/thai-language-pack.png)

[อ่านภาษาไทย](README.th.md) · [Download ZIP v1.1.2](https://github.com/X13YZ0/hermes-thai-language-pack/releases/download/v1.1.2/hermes-thai-language-pack-1.1.2.zip) · [Release notes](https://github.com/X13YZ0/hermes-thai-language-pack/releases/tag/v1.1.2) · [Report a translation issue](https://github.com/X13YZ0/hermes-thai-language-pack/issues/new)

Use **Hermes Agent 1.1.2** in Thai on Desktop, CLI, Gateway, and TUI. This community pack changes menus, buttons, and system messages. It leaves chat replies and tool output in their original language.

## Install

Disable any other Thai language pack first. Hermes uses the same language code (`th`) for all of them. Run these commands in a terminal or PowerShell to install the pinned release:

```sh
hermes plugins install X13YZ0/hermes-thai-language-pack --ref 4cab289ea7e4aec18508410f55958cdc5d2350c5 --no-enable
hermes plugins enable hermes-thai-language-pack
hermes config set display.language th
```

Hermes may show `custom (unreviewed) source` because this package comes directly from GitHub. Hermes Market has not reviewed it.

Restart Hermes and any running Gateway or TUI sessions. On Desktop, open **Settings → Appearance → Language** and check that **ภาษาไทย (Thai Language Pack)** is selected.

<details>
<summary>Install from a ZIP on Windows</summary>

1. Download [hermes-thai-language-pack-1.1.2.zip](https://github.com/X13YZ0/hermes-thai-language-pack/releases/download/v1.1.2/hermes-thai-language-pack-1.1.2.zip) rather than the source code archive.
2. Run `hermes config path` in PowerShell. Open the folder containing your profile's `config.yaml`.
3. Create `plugins\hermes-thai-language-pack` in that folder. Extract the ZIP there without overwriting an existing pack. You should see `plugin.yaml` alongside `locales`, with no extra folder in between.
4. Run the commands below, then restart Hermes.

```powershell
hermes plugins info hermes-thai-language-pack
hermes plugins enable hermes-thai-language-pack
hermes config set display.language th
```

The ZIP contains only language data, documentation, and the license. You don't need a separate Python installation.

Release ZIP SHA-256: `5546b3688b17bbeffe4845b898e83230ba95c72a1e9d7a707fec7b819393d9f3`

</details>

<details>
<summary>Troubleshoot missing translations or switch back to English</summary>

Run `hermes config get display.language` and check for `th`. Run `hermes plugins info hermes-thai-language-pack` to confirm the pack is enabled. Some Desktop messages still appear in English.

To switch back, select English before disabling the pack, then restart Hermes:

```sh
hermes config set display.language en
hermes plugins disable hermes-thai-language-pack
```

</details>

## Translation coverage

The pack matches **13,198 of 13,218 keys (99.85%)** in [Hermes Agent 1.1.2](https://github.com/NousResearch/hermes-agent/tree/v1.1.2). This measures key coverage, not translation quality or the percentage of screens fully in Thai.

| Interface | Matched | Reference | Missing |
| :--- | ---: | ---: | ---: |
| Desktop | 8,012 | 8,032 | 20 |
| CLI, Gateway, and platforms | 3,704 | 3,704 | 0 |
| TUI | 1,482 | 1,482 | 0 |

Compared with the original pack, this version covers **3,747 additional keys** against the same reference. The remaining 20 Desktop entries use lists or conditional text, such as composer hints and sidebar controls. Hermes uses its own wording for those entries.

[Original coverage](reports/baseline.json) · [Current coverage and missing keys](reports/coverage.json) · [Thai glossary](GLOSSARY.md)

## Contribute

[Open an issue](https://github.com/X13YZ0/hermes-thai-language-pack/issues/new) with your Hermes version, the screen name, the current text, and your suggested translation. For example, on the scheduled jobs screen, `สร้างงานใหม่` describes the action more clearly than `Cron ใหม่`. Remove private information from screenshots before posting.

<details>
<summary>Check translations and build a ZIP</summary>

Use Python 3.10 or later with PyYAML 6. Run `hermes --version` to locate your Hermes installation. Point `--reference` at the **Hermes** `locales` directory, not the one in this repository.

```powershell
python -m pip install 'PyYAML>=6,<7'
python tools/check.py --reference "C:\path\to\hermes-agent\locales"
python tools/check.py --reference "C:\path\to\hermes-agent\locales" --json --strict
python -m unittest discover -s tests
hermes plugins validate . --json
python tools/package.py dist/hermes-thai-language-pack-1.1.2.zip
```

The checker reads `en.yaml`, `_keys.desktop.json`, and `_keys.tui.json`. It flags missing, obsolete, and duplicate keys, invalid types, Core placeholder mismatches, and incorrect `{name}` placeholders in the four Desktop entries listed in `DESKTOP_NAMED`. The Desktop and TUI catalogs contain only keys. Check meaning and argument order against the English source separately.

Exit code `0` means the check passed. Code `1` indicates a placeholder mismatch or, in strict mode, missing or obsolete keys. Code `2` indicates unreadable or malformed input. For this release, `--strict` returns `1` because of the 20 intentional omissions. The packaging script refuses to overwrite an existing ZIP.

</details>

## Credits and license

[X13YZ0](https://github.com/X13YZ0) maintains this independent community project based on [shoesroom13/hermes-lang-thai](https://github.com/shoesroom13/hermes-lang-thai/tree/0c2f11bba4225fca17c7bf348c350bf55c3fdc18) v1.1.0. It is not an official release from Nous Research or the original author.

Copyright (c) 2026 shoesroom13. Keep the original copyright notice and the full [MIT license](LICENSE) with any redistribution.

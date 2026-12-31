# 🗂️ File Organizer CLI

[![CI](https://github.com/Neaterry6/file-organizer-cli/actions/workflows/ci.yml/badge.svg)](https://github.com/Neaterry6/file-organizer-cli/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

Organize messy folders by type or date, find duplicates by hash, and sync backups — dry-run first, always.

Part of the open-source toolkit by [Neaterry6](https://github.com/Neaterry6) — see the profile for the full suite (scrapers, builders, security, screenshot and media tools).

## ✨ Features

- `organize ~/Downloads` — sort into Images/Videos/Audio/Documents/Archives/Code/Other
- Organize by date instead: `--by date` → `2026/2026-12/`
- Dry-run by default; nothing moves until you pass `--apply`
- `dupes ~/folder` — duplicate finder by SHA-256 with wasted-space report
- `sync SRC DST` — backup mirror, copies only new/changed files

## 📦 Install

Requires Python 3.10+.

```bash
pip install git+https://github.com/Neaterry6/file-organizer-cli
```

Or from a clone (editable, for development):

```bash
git clone https://github.com/Neaterry6/file-organizer-cli
cd file-organizer-cli
pip install -e .
```

## 🚀 Usage

```bash
file-organizer organize ~/Downloads            # dry-run preview
file-organizer organize ~/Downloads --apply
file-organizer organize ~/Photos --by date --apply
file-organizer dupes ~/Documents
file-organizer sync ~/Projects /mnt/backup/Projects --apply
```

Run `file-organizer --help` for every option.

## ⚖️ Responsible use

Only use this tool on sites, media, devices and files you own or have explicit permission to work with. No DRM, paywall or access-control bypass. See [SECURITY.md](SECURITY.md).

## 🛠️ Development

```bash
pip install -e .
python -m unittest discover -s tests -v
```

## 📄 License

MIT © Akewushola Abdulbakri Temitope ([Neaterry6](https://github.com/Neaterry6)) — see [LICENSE](LICENSE).

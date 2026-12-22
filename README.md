# AstroVault

Finds out whether files have changed. It records a SHA-256 fingerprint for everything in a folder, then tells you what was added, removed or altered since.

[![AstroVault drawing each file from its fingerprint](https://raw.githubusercontent.com/NOVALENTI/NOVALENTI/main/workbench/img/vault.png)](https://novalenti-workbench.onrender.com/#vault)

**[Try it in your browser](https://novalenti-workbench.onrender.com/#vault)** and see a single moved comma get caught. This repository holds the Python tool, which handles whole folders and files of any size.

## Use it

Python 3.10 or later, with nothing to install.

```bash
python astrovault.py index ./archive ./manifest.json
python astrovault.py verify ./archive ./manifest.json
```

```json
{
  "added": [],
  "missing": [],
  "changed": ["contracts/2026-04.pdf"]
}
```

`verify` exits with 1 when anything differs, so it can run on a schedule and raise an alert.

## Good for

- Showing that delivered files are the ones you approved
- Checking a backup or a transfer
- Noticing silent damage in an archive

## Decisions worth knowing

- **It reads in 1 MB blocks**, so file size isn’t limited by memory.
- **It won’t overwrite a manifest.** Losing the original record would defeat the purpose.
- **It skips symbolic links**, so it never reads outside the folder you chose.

## Limits

It detects change but can’t undo it. Someone who can edit both the files and the manifest can hide a change, so keep the manifest somewhere else. File names appear in the manifest and may be sensitive.

## Tests

```bash
python -m pytest -q
```

## Rights

© 2026 Valentino Herrera. All rights reserved. You may view and fork this repository under GitHub’s terms. For commercial use or adapted versions, email [valentinoherreraofficial@gmail.com](mailto:valentinoherreraofficial@gmail.com).

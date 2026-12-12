# AstroVault — File Integrity & Archive Intelligence

**[Try the interactive browser application](https://novalenti-workbench.onrender.com/#vault)** — no installation required. This browser implementation complements the repository's original software.


A dependency-free Python utility for building a reproducible inventory of local archives and detecting file changes using SHA-256 fingerprints.

## Capabilities
- Recursively index regular files with relative paths, byte sizes and cryptographic hashes.
- Compare an archive against a saved baseline; report added, missing and changed files.
- Machine-readable JSON results and nonzero exit code when changes are detected.
- Excludes symbolic links and the manifest itself. Does not upload or modify indexed files.

## Getting started
Python 3.10 or later:

```bash
python astrovault.py index ./archive ./manifest.json
python astrovault.py verify ./archive ./manifest.json
```

The index command refuses to overwrite an existing manifest. Keep the manifest in a trusted location; a hash comparison is not a backup, digital signature or protection against someone modifying both the archive and manifest. File names may be sensitive: keep manifests private when needed.

## Scope
Local command-line implementation, initialized in December 2026. No hosted storage, encryption, backup recovery or cloud synchronization is claimed. AI-assisted implementation; deployment and independent runtime verification are pending.

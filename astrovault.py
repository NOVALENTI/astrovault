"""AstroVault: local file inventory and SHA-256 integrity verification."""
import argparse
import hashlib
import json
from pathlib import Path

def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024*1024), b""):
            h.update(block)
    return h.hexdigest()

def inventory(root, excluded=None):
    root = root.resolve()
    if not root.is_dir():
        raise ValueError("Root must be a directory")
    entries = {}
    for p in sorted(root.rglob("*")):
        if p.is_symlink() or not p.is_file() or not p.resolve().is_relative_to(root) or p.resolve() == excluded:
            continue
        entries[p.relative_to(root).as_posix()] = {"bytes": p.stat().st_size, "sha256": digest(p)}
    return entries

def compare(old, new):
    return {"added": sorted(new.keys()-old.keys()), "missing": sorted(old.keys()-new.keys()),
            "changed": sorted(k for k in old.keys() & new.keys() if old[k]!=new[k])}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("action", choices=["index","verify"])
    p.add_argument("root", type=Path)
    p.add_argument("manifest", type=Path)
    a = p.parse_args()
    try:
        if a.manifest.is_symlink():
            raise ValueError("Manifest must not be a symlink")
        current = inventory(a.root, a.manifest.resolve())
        if a.action == "index":
            with a.manifest.open("x", encoding="utf-8") as f:
                json.dump({"version":1,"files":current}, f, indent=2)
            print(f"Indexed {len(current)} files.")
            return 0
        baseline = json.loads(a.manifest.read_text(encoding="utf-8"))
        if baseline.get("version") != 1 or not isinstance(baseline.get("files"), dict):
            raise ValueError("Unsupported manifest format")
        result = compare(baseline["files"], current)
        print(json.dumps(result, indent=2))
        return int(any(result.values()))
    except (OSError, ValueError, AttributeError) as e:
        p.error(str(e))

if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Validate the shipped UI catalog and calculate its revision."""

import argparse
import hashlib
import json
from pathlib import Path
import sys

from ui_matrix import combinations

CATALOG = Path(__file__).resolve().parents[1] / "assets" / "ui-catalog"


def check_catalog(root: Path = CATALOG) -> tuple[str, set[str]]:
    expected = combinations()
    manifest_file = root / "catalog.json"
    manifest = json.loads(manifest_file.read_text(encoding="utf-8"))
    examples = manifest.get("examples") if isinstance(manifest, dict) else None
    if not isinstance(examples, dict) or set(examples) != set(expected):
        raise ValueError("Catalog must list UI01–UI36 exactly once.")

    paths = ["catalog.json", "index.html", "catalog.css", "demo.js"]
    for identifier, skills in expected.items():
        row = examples[identifier]
        entry = f"examples/{identifier}.html"
        if not isinstance(row, dict) or row.get("file") != entry or row.get("skills") != skills:
            raise ValueError(f"{identifier}: file or assigned skills do not match the catalog.")
        evidence = row.get("evidence")
        if (not isinstance(evidence, dict) or set(evidence) != set(skills.values())
                or any(not isinstance(note, str) or not note.strip() for note in evidence.values())):
            raise ValueError(f"{identifier}: evidence is required for all four skills.")
        paths.extend((entry, f"previews/{identifier}.png"))

    digest = hashlib.sha256()
    for path in paths:
        blob = (root / path).read_bytes()
        if not blob.strip():
            raise ValueError(f"Empty catalog file: {path}")
        digest.update(path.encode("utf-8") + b"\\0" + hashlib.sha256(blob).digest())
    return digest.hexdigest(), set(examples)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog-dir", type=Path, default=CATALOG)
    options = parser.parse_args()
    try:
        revision, examples = check_catalog(options.catalog_dir)
    except (OSError, ValueError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"{len(examples)} examples ready. Catalog revision sha256:{revision}")
    return 0


if __name__ == "__main__":
    sys.exit(main())


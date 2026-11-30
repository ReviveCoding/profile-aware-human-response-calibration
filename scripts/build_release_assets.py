from __future__ import annotations

import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "release_assets"
ASSETS = [
    ("docs/TECHNICAL_REPORT.md", "Technical_Report.md"),
    ("docs/ARCHITECTURE.md", "Architecture.md"),
    ("docs/REPRODUCIBILITY.md", "Reproducibility.md"),
    ("docs/CLAIMS_AND_LIMITATIONS.md", "Claims_and_Limitations.md"),
    ("results/summary.json", "Result_Summary.json"),
    ("results/key_metrics.csv", "Key_Metrics.csv"),
    ("CHANGELOG.md", "CHANGELOG.md"),
    ("CITATION.cff", "CITATION.cff"),
]


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    shutil.rmtree(OUT, ignore_errors=True)
    OUT.mkdir()
    for source, name in ASSETS:
        shutil.copy2(ROOT / source, OUT / name)
    manifest = [
        {"file": path.name, "bytes": path.stat().st_size, "sha256": digest(path)}
        for path in sorted(OUT.iterdir())
    ]
    (OUT / "SHA256SUMS.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"Built {len(manifest)} release assets.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
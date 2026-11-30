from __future__ import annotations

import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dist"


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    shutil.rmtree(OUT, ignore_errors=True)
    OUT.mkdir()
    for source, name in [
        (ROOT / "docs" / "TECHNICAL_REPORT.md", "Technical_Report.md"),
        (ROOT / "results" / "summary.json", "Result_Summary.json"),
        (ROOT / "results" / "key_metrics.csv", "Key_Metrics.csv"),
    ]:
        shutil.copy2(source, OUT / name)
    manifest = [{"file": p.name, "bytes": p.stat().st_size, "sha256": digest(p)} for p in sorted(OUT.iterdir())]
    (OUT / "SHA256SUMS.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"Built {len(manifest)} release assets.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

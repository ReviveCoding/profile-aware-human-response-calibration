from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "README.md", "RELEASE_NOTES.md", "LICENSE.md", "CITATION.cff", "pyproject.toml",
    "docs/TECHNICAL_REPORT.md", "results/summary.json", ".github/repository-metadata.json",
    ".github/workflows/ci.yml", ".github/workflows/release.yml",
]


def main() -> int:
    missing = [path for path in REQUIRED if not (ROOT / path).is_file()]
    if missing:
        raise SystemExit("Missing required files: " + ", ".join(missing))
    json.loads((ROOT / "results" / "summary.json").read_text(encoding="utf-8"))
    metadata = json.loads((ROOT / ".github" / "repository-metadata.json").read_text(encoding="utf-8"))
    if not metadata.get("description") or len(metadata.get("topics", [])) < 5:
        raise SystemExit("Repository metadata is incomplete")
    print("Repository validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

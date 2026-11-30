from __future__ import annotations

import json
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "README.md",
    "CHANGELOG.md",
    "CONTRIBUTING.md",
    "SECURITY.md",
    "RELEASE_NOTES.md",
    "LICENSE.md",
    "CITATION.cff",
    "pyproject.toml",
    "docs/ARCHITECTURE.md",
    "docs/TECHNICAL_REPORT.md",
    "docs/REPRODUCIBILITY.md",
    "docs/CLAIMS_AND_LIMITATIONS.md",
    "examples/quickstart.py",
    "results/summary.json",
    "results/key_metrics.csv",
    ".github/repository-metadata.json",
    ".github/workflows/ci.yml",
    ".github/workflows/release.yml",
    ".github/dependabot.yml",
    ".github/CODEOWNERS",
]


def main() -> int:
    missing = [path for path in REQUIRED if not (ROOT / path).is_file()]
    if missing:
        raise SystemExit("Missing required files: " + ", ".join(missing))

    summary = json.loads((ROOT / "results" / "summary.json").read_text(encoding="utf-8"))
    if summary.get("scope") != "synthetic known-support research preview":
        raise SystemExit("Result scope is missing or unexpected")
    if summary.get("audit", {}).get("observed_false_approvals") != 0:
        raise SystemExit("Compact audit summary is inconsistent")

    metadata = json.loads((ROOT / ".github" / "repository-metadata.json").read_text(encoding="utf-8"))
    if not metadata.get("description") or len(metadata.get("topics", [])) < 10:
        raise SystemExit("Repository metadata is incomplete")
    if len(metadata["topics"]) != len(set(metadata["topics"])):
        raise SystemExit("Repository topics contain duplicates")

    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
    if project.get("name") != "profile-aware-human-response-calibration":
        raise SystemExit("Unexpected package name")
    if project.get("requires-python") != ">=3.11":
        raise SystemExit("Python support metadata is inconsistent")
    if not project.get("readme") or not project.get("urls"):
        raise SystemExit("Package metadata is incomplete")

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for heading in ("## Overview", "## Quick start", "## Evidence boundaries", "## Citation"):
        if heading not in readme:
            raise SystemExit(f"README is missing {heading}")

    print("Repository validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
from __future__ import annotations

import re
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
IGNORED_PREFIXES = ("http://", "https://", "mailto:", "#")


def local_target(markdown: Path, raw: str) -> Path | None:
    target = raw.strip().split(maxsplit=1)[0].strip("<>")
    if not target or target.startswith(IGNORED_PREFIXES):
        return None
    target = unquote(target.split("#", 1)[0])
    if not target:
        return None
    return (markdown.parent / target).resolve()


def main() -> int:
    failures: list[str] = []
    for markdown in sorted(ROOT.rglob("*.md")):
        if any(part in {".git", ".venv", "dist", "build"} for part in markdown.parts):
            continue
        text = markdown.read_text(encoding="utf-8")
        for match in LINK.finditer(text):
            target = local_target(markdown, match.group(1))
            if target is not None and not target.exists():
                failures.append(f"{markdown.relative_to(ROOT)} -> {match.group(1)}")
    if failures:
        raise SystemExit("Broken local Markdown links:\n" + "\n".join(failures))
    print("Markdown link validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
#!/usr/bin/env python3
"""Check a pedal repository against hardware-repo-standard.md.

Usage: python check_repo.py PATH [PATH ...]

Prints FAIL for things that break the standard, WARN for things that need a
look (leftover clutter, unfilled notes). Exits 1 if any repository has a FAIL.
"""
import hashlib
import sys
from pathlib import Path

STANDARD_URL = "perspective-amplification/standards"
# SHA-256 of the CERN-OHL-S-2.0 text (SPDX copy), with line endings normalised and outer whitespace stripped
LICENSE_SHA256 = "d669362ae2fd389883a6066769eb257edab2879f17fe95780e9e446253226a13"
REQUIRED = ["AGENTS.md", "README.md", "LICENSE", ".gitignore", ".gitattributes"]
CLUTTER_DIRS = ("_backup",)
CLUTTER_FILES = ("debug.log",)
CLUTTER_SUFFIXES = (".zip", ".stl", ".eprj_backup", ".bak")


def norm(text: str) -> str:
    return text.replace("\r\n", "\n").strip()


def walk(root: Path):
    for p in root.rglob("*"):
        if ".git" in p.relative_to(root).parts:
            continue
        yield p


def check(root: Path) -> int:
    fails, warns = [], []
    fail, warn = fails.append, warns.append

    for name in REQUIRED:
        if not (root / name).is_file():
            fail(f"missing {name}")

    lic = root / "LICENSE"
    if lic.is_file():
        digest = hashlib.sha256(norm(lic.read_text(encoding="utf-8", errors="replace")).encode()).hexdigest()
        if digest != LICENSE_SHA256:
            fail("LICENSE is not the unmodified CERN-OHL-S-2.0 text")

    for d in ("hardware", "mechanical", "assets", "docs/reference"):
        if not (root / d).is_dir():
            (fail if d in ("hardware", "mechanical") else warn)(f"missing folder {d}/")
    hw = root / "hardware"
    if hw.is_dir() and not (list(hw.glob("*.eprj2")) + list(hw.glob("*.eprj"))):
        fail("hardware/ has no EasyEDA project (*.eprj2 or *.eprj)")
    if not (root / "mechanical" / "Legend.dxf").is_file():
        warn("mechanical/Legend.dxf not found")

    for p in root.iterdir():
        if p.is_file() and (p.suffix in (".eprj2", ".eprj") or p.name == "Legend.dxf"):
            fail(f"{p.name} should be in hardware/ or mechanical/, not the repository root")

    for f in ("README.md", "AGENTS.md"):
        p = root / f
        if p.is_file():
            t = p.read_text(encoding="utf-8", errors="replace")
            if "{{" in t:
                fail(f"{f} still has {{{{...}}}} placeholders")
            if "[Check:" in t:
                warn(f"{f} still has [Check: ...] notes")
    readme = root / "README.md"
    if readme.is_file():
        t = readme.read_text(encoding="utf-8", errors="replace")
        for needle in ("CERN-OHL-S", "Source location:"):
            if needle not in t:
                fail(f"README.md has no '{needle}'")
    agents = root / "AGENTS.md"
    if agents.is_file() and STANDARD_URL not in agents.read_text(encoding="utf-8", errors="replace"):
        warn("AGENTS.md does not link to the standards repository")

    for p in walk(root):
        rel = p.relative_to(root).as_posix()
        if p.is_dir() and p.name.endswith(CLUTTER_DIRS):
            warn(f"backup folder: {rel}/")
        elif p.is_file() and (p.name in CLUTTER_FILES or p.name.endswith(CLUTTER_SUFFIXES)):
            warn(f"clutter: {rel}")
        elif p.is_file() and p.suffix == ".pdf" and not rel.startswith("docs/reference/"):
            warn(f"PDF outside docs/reference/: {rel} (third-party documents must not be committed)")

    print(f"{root.name}: {'OK' if not fails else 'FAIL'}")
    for m in fails:
        print(f"  FAIL  {m}")
    for m in warns:
        print(f"  WARN  {m}")
    return 1 if fails else 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    sys.exit(max(check(Path(a).resolve()) for a in sys.argv[1:]))

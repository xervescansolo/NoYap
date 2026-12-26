#!/usr/bin/env python3
"""Install NoYap skill (by nyxora_xd) for AI agents. Stdlib only.

Usage:
  python3 install.py              # auto-detect skill dirs, install to all found
  python3 install.py <dir>        # install into <dir>/no-yap
  python3 install.py --dry-run    # show targets, copy nothing
"""
import os, shutil, sys
from pathlib import Path

SRC = Path(__file__).resolve().parent
FILES = ["SKILL.md", "README.md", "LICENSE",
         "scripts/noyap.py", "scripts/noyap.js"]

def targets():
    home = Path.home()
    cands = [home / ".muse/skills", home / ".config/claude/skills",
             home / ".codex/skills", home / ".agents/skills",
             Path.cwd() / "skills", Path.cwd() / ".muse/skills"]
    found = [c for c in cands if c.parent.exists()]
    return found or [home / ".agents/skills"]

def install(dest_root, dry=False):
    dest = Path(dest_root) / "no-yap"
    for rel in FILES:
        src, dst = SRC / rel, dest / rel
        print(f"{'[dry] ' if dry else ''}{src.name} -> {dst}")
        if not dry:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
    return dest

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--dry-run"]
    dry = "--dry-run" in sys.argv
    roots = [Path(args[0])] if args else targets()
    for r in roots:
        d = install(r, dry)
        print(f"NoYap installed: {d}" if not dry else f"NoYap would install: {d}")
    print("Done. Tell your agent: use the no-yap skill.")

#!/usr/bin/env python3
"""Install the capgemini-decks skill into Claude, GitHub Copilot, Codex, OpenCode and any Agent Skills tool.

    python install.py                      # interactive menu
    python install.py claude copilot       # personal install for those tools
    python install.py all --project        # into the current project folder instead of your home
    python install.py codex --deps         # also pip-install the Python requirements
    python install.py --list               # show where each tool reads skills
    python install.py claude --uninstall

Tools: claude, copilot, codex, opencode, agents (generic ~/.agents/skills: also read by Copilot, Codex, OpenCode
and other tools that follow the Agent Skills standard), all. Use --dest <folder> for any other tool.
No dependencies: standard library only.
"""
import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

NAME = "capgemini-decks"
HERE = Path(__file__).resolve().parent
SRC = next((p for p in (HERE / "skills" / NAME, HERE / NAME, HERE) if (p / "SKILL.md").exists()), None)

HOME = Path.home()
CODEX_HOME = Path(os.environ.get("CODEX_HOME", HOME / ".codex"))
USER = {
    "claude": HOME / ".claude" / "skills",
    "copilot": HOME / ".copilot" / "skills",
    "codex": CODEX_HOME / "skills",
    "opencode": HOME / ".config" / "opencode" / "skills",
    "agents": HOME / ".agents" / "skills",
}
PROJECT = {
    "claude": Path(".claude/skills"),
    "copilot": Path(".github/skills"),
    "codex": Path(".agents/skills"),
    "opencode": Path(".opencode/skills"),
    "agents": Path(".agents/skills"),
}
LABEL = {"claude": "Claude Code", "copilot": "GitHub Copilot", "codex": "OpenAI Codex", "opencode": "OpenCode",
         "agents": "Generic (.agents/skills)"}


def targets(tools, project):
    table = PROJECT if project else USER
    seen, out = set(), []
    for t in tools:
        dest = (Path.cwd() / table[t]) if project else table[t]
        if dest not in seen:
            seen.add(dest)
            out.append((t, dest))
    return out


def copy_skill(dest_root, link):
    dest = dest_root / NAME
    if dest.is_symlink() or dest.is_file():
        dest.unlink()
    elif dest.exists():
        shutil.rmtree(dest)
    dest_root.mkdir(parents=True, exist_ok=True)
    if link:
        dest.symlink_to(SRC, target_is_directory=True)
    else:
        shutil.copytree(SRC, dest, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store"))
    return dest


def remove_skill(dest_root):
    dest = dest_root / NAME
    if dest.is_symlink() or dest.is_file():
        dest.unlink()
        return True
    if dest.exists():
        shutil.rmtree(dest)
        return True
    return False


def menu():
    print("Where do you want to install the skill?")
    keys = list(LABEL)
    for i, k in enumerate(keys, 1):
        print(f"  {i}. {LABEL[k]:26s} {USER[k]}")
    print(f"  {len(keys) + 1}. All of the above")
    raw = input("Numbers separated by commas (e.g. 1,3): ").strip()
    pick = [int(x) for x in raw.replace(" ", "").split(",") if x.isdigit()]
    if len(keys) + 1 in pick:
        return keys
    return [keys[i - 1] for i in pick if 1 <= i <= len(keys)]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tools", nargs="*", help="claude copilot codex opencode agents all")
    ap.add_argument("--project", action="store_true", help="install into the current folder (shared with the repo) instead of your home")
    ap.add_argument("--dest", help="skills folder of any other tool")
    ap.add_argument("--link", action="store_true", help="symlink instead of copy (for development)")
    ap.add_argument("--deps", action="store_true", help="pip install the Python requirements")
    ap.add_argument("--uninstall", action="store_true")
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args()

    if a.list:
        print(f"{'Tool':26s} {'Personal':45s} Project")
        for k in LABEL:
            print(f"{LABEL[k]:26s} {str(USER[k]):45s} {PROJECT[k]}")
        return 0
    if SRC is None:
        print("Cannot find the skill folder (expected skills/capgemini-decks next to install.py).")
        return 1

    chosen = list(LABEL) if "all" in a.tools else [t for t in a.tools if t in LABEL]
    bad = [t for t in a.tools if t not in LABEL and t != "all"]
    if bad:
        print("Unknown tool(s):", ", ".join(bad), "- use --list")
        return 1
    dests = []
    if a.dest:
        dests.append(("custom", Path(a.dest).expanduser()))
    if not chosen and not a.dest:
        chosen = menu()
    dests += targets(chosen, a.project)
    if not dests:
        print("Nothing selected.")
        return 1

    for tool, root in dests:
        if a.uninstall:
            print(f"[{'removed' if remove_skill(root) else 'not found'}] {tool}: {root / NAME}")
        else:
            try:
                print(f"[ok] {LABEL.get(tool, tool)}: {copy_skill(root, a.link)}")
            except OSError as e:
                print(f"[FAIL] {tool}: {e}")
                return 1
    if a.uninstall:
        return 0

    req = SRC / "scripts" / "requirements.txt"
    if a.deps and req.exists():
        print("Installing Python requirements...")
        subprocess.call([sys.executable, "-m", "pip", "install", "-r", str(req)])
    chk = SRC / "scripts" / "setup_check.py"
    if chk.exists():
        print("\nEnvironment check:")
        subprocess.call([sys.executable, str(chk)])
    print("\nDone. Restart your tool (or open a new session) and ask: 'Hazme una oferta de Capgemini sobre ...'")
    return 0


if __name__ == "__main__":
    sys.exit(main())

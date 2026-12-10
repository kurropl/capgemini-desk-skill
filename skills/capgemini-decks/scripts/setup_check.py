"""Check that this machine can build Capgemini decks. Run: python setup_check.py
Prints one line per check and exits 1 when something required is missing."""
import importlib
import os
import sys

REQ = [("pptx", "python-pptx"), ("openpyxl", "openpyxl"), ("jsonschema", "jsonschema"), ("PIL", "pillow")]
bad = 0

if sys.version_info < (3, 9):
    print("[FAIL] Python 3.9+ needed, found", sys.version.split()[0])
    bad += 1
else:
    print("[ok]   Python", sys.version.split()[0])

for mod, pkg in REQ:
    try:
        importlib.import_module(mod)
        print(f"[ok]   {pkg}")
    except ImportError:
        print(f"[FAIL] {pkg} missing: pip install {pkg}")
        bad += 1


def has_ubuntu_sans():
    dirs = []
    if sys.platform.startswith("win"):
        dirs = [os.path.join(os.environ.get("WINDIR", "C:\\Windows"), "Fonts"),
                os.path.join(os.environ.get("LOCALAPPDATA", ""), "Microsoft", "Windows", "Fonts")]
    elif sys.platform == "darwin":
        dirs = ["/Library/Fonts", os.path.expanduser("~/Library/Fonts")]
    else:
        dirs = ["/usr/share/fonts", os.path.expanduser("~/.fonts"), os.path.expanduser("~/.local/share/fonts")]
    for d in dirs:
        for root, _, files in os.walk(d):
            if any("ubuntu" in f.lower() and "sans" in f.lower() or f.lower().startswith("ubuntu-") for f in files):
                return True
    return False


if has_ubuntu_sans():
    print("[ok]   Ubuntu Sans font found")
else:
    print("[warn] Ubuntu Sans not found: the deck renders with Arial fallback. Install it from https://fonts.google.com/specimen/Ubuntu+Sans")

print("[info] Optional: set meta.logo_path to the official white Capgemini logo PNG (never redraw the logo)")
sys.exit(1 if bad else 0)

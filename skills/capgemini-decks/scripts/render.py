"""Render a storyline spec. Usage: python render.py <spec.json> [--out DIR] [--theme navy] [--font-pair arial]"""
import sys as _s
for _st in (_s.stdout, _s.stderr):
    try:
        _st.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from renderer.__main__ import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main())

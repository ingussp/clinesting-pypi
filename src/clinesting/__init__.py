import os
import sys
from pathlib import Path


def binary_path() -> Path:
    base = Path(__file__).parent / "bin"
    name = "clinesting.exe" if sys.platform == "win32" else "clinesting"
    p = base / name
    if not p.exists():
        raise FileNotFoundError(f"clinesting binary not found at {p}")
    if sys.platform != "win32":
        os.chmod(p, 0o755)
    return p


def run(args=None):
    import subprocess

    return subprocess.run([str(binary_path()), *(args or [])])

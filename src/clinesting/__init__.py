"""clinesting: Python wrapper around the native CLI-nesting executable."""

import os
import sys
from pathlib import Path


def binary_path() -> Path:
    """Return the path to the bundled native CLI-nesting executable."""
    base = Path(__file__).parent / "bin"
    name = "clinesting.exe" if sys.platform == "win32" else "clinesting"
    path = base / name
    if not path.is_file():
        raise FileNotFoundError(
            f"clinesting binary not found at {path}. "
            "Reinstall the package or build a wheel with the binary bundled."
        )
    if sys.platform != "win32":
        os.chmod(path, 0o755)
    return path


def run(args=None):
    """Run the bundled binary and return the CompletedProcess."""
    import subprocess

    return subprocess.run([str(binary_path()), *(args or [])])

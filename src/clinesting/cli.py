"""Console entry point for clinesting."""

import sys

from . import binary_path


def main():
    """Forward CLI arguments to the native binary and exit with its code."""
    import subprocess

    sys.exit(subprocess.run([str(binary_path()), *sys.argv[1:]]).returncode)

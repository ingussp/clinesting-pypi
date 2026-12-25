import sys

from . import binary_path


def main():
    import subprocess

    # Forward all CLI arguments and return the same exit code.
    sys.exit(subprocess.call([str(binary_path()), *sys.argv[1:]]))

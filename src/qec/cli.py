from __future__ import annotations

import argparse
import subprocess
import sys


def main() -> None:
    p = argparse.ArgumentParser(prog="qec", description="QEC Playground CLI")
    p.add_argument(
        "command",
        choices=["repetition", "surface", "all", "threshold"],
        help="What to run",
    )
    args = p.parse_args()

    cmd_map = {
        "repetition": ("experiments/run_repetition.py",),
        "surface": ("experiments/run_surface.py",),
        "threshold": ("experiments/run_surface_threshold.py",),
        "all": ("experiments/run_all.py",),
    }

    script = cmd_map[args.command][0]
    raise SystemExit(subprocess.call([sys.executable, script]))

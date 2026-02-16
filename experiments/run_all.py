import subprocess
import sys

def main():
    scripts = [
        "experiments/run_repetition.py",
        "experiments/run_surface.py",
        "experiments/run_surface_threshold.py",
    ]
    for s in scripts:
        code = subprocess.call([sys.executable, s])
        if code != 0:
            raise SystemExit(code)

if __name__ == "__main__":
    main()

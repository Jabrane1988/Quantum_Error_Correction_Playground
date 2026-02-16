import subprocess
import sys

def test_cli_help_runs():
    code = subprocess.call([sys.executable, "-m", "qec.cli", "--help"])
    assert code == 0

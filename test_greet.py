import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).with_name("greet.py")


def run(*args: str) -> str:
    return subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True).stdout.strip()


def test_two_word_name():
    assert run("Ada", "Lovelace") == "Hello, Ada Lovelace!"


def test_no_name():
    assert run() == "Hello, world!"

import subprocess
import sys


def run(*args: str) -> str:
    return subprocess.run([sys.executable, "greet.py", *args], capture_output=True, text=True).stdout.strip()


def test_two_word_name():
    assert run("Ada", "Lovelace") == "Hello, Ada Lovelace!"


def test_no_name():
    assert run() == "Hello, world!"

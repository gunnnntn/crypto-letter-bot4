#!/usr/bin/env python3
"""Tests for main.py: gate length, letter shape, output-dir override."""

import os
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import main  # noqa: E402


def test_letter_within_gate_and_target():
    text = main.LETTER + "\n"
    assert 1 <= len(text) <= 700, len(text)
    assert 550 <= len(text) <= 680, len(text)
    assert text.strip()


def test_letter_shape():
    text = main.LETTER
    assert text.startswith("Hey,")
    assert text.rstrip().endswith("— Me")
    # One lesson, plainly stated; no jargon stack.
    assert "one plain sentence" in text
    for jargon in ("HODL", "diamond hands", "DYOR", "stop-loss", "leverage"):
        assert jargon not in text


def test_writes_to_makefun_output_dir():
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
        subprocess.run(
            [sys.executable, str(Path(__file__).parent / "main.py")],
            check=True,
            env=env,
        )
        written = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
        assert written == main.LETTER + "\n"
        assert 1 <= len(written) <= 700


def test_default_path_is_absolute_output():
    env = dict(os.environ)
    env.pop("MAKEFUN_OUTPUT_DIR", None)
    old = os.environ.pop("MAKEFUN_OUTPUT_DIR", None)
    try:
        assert main.output_path() == Path("/output/entry.txt")
    finally:
        if old is not None:
            os.environ["MAKEFUN_OUTPUT_DIR"] = old


if __name__ == "__main__":
    test_letter_within_gate_and_target()
    test_letter_shape()
    test_writes_to_makefun_output_dir()
    test_default_path_is_absolute_output()
    print(f"all tests passed; entry.txt is {len(main.LETTER) + 1} characters")

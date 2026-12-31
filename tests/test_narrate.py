"""
File: test_narrate.py
Author: AI Assistant
Created: 2026-12-31
Purpose: Check that captions respect the word limit and keep the Shorts default.
Usage: .venv/bin/python tests/test_narrate.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from narrate import captions

TEXT = "This one small tool lets Claude check an order"


def longest(caps: list[dict]) -> int:
    return max(len(c["text"].split()) for c in caps)


default, wide = captions(TEXT, 0.0, 3.0), captions(TEXT, 0.0, 3.0, max_words=8)
assert longest(default) <= 4, default
assert 4 < longest(wide) <= 8, wide
for caps in (default, wide):
    assert " ".join(c["text"] for c in caps) == TEXT
    assert abs(caps[-1]["end"] - 3.0) < 1e-9
for bad in (0, -1, "8", True):
    try:
        captions(TEXT, 0.0, 3.0, max_words=bad)
    except ValueError:
        continue
    raise AssertionError(f"max_words={bad!r} should be refused")
print("caption tests ok")

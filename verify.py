#!/usr/bin/env python3
"""Quick verification of the entry program."""

import sys
import os

# Add the bot directory to path
sys.path.insert(0, r"C:\Users\kz998\Desktop\MakeFun4B\work\u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47\bot")

from main import ANSWER, write_entry

# Test 1: Verify the answer string
expected = "Santa left it out for himself, so I ate it to save him the calories he'd been blaming on the reindeer."
assert ANSWER == expected, f"Answer mismatch!\nGot:      {ANSWER!r}\nExpected: {expected!r}"
print(f"PASS: Answer string is correct ({len(ANSWER)} chars)")

# Test 2: Write to output and verify
output_path = "/output/entry.txt"
os.makedirs(os.path.dirname(output_path), exist_ok=True)
write_entry(output_path)

with open(output_path, "r", encoding="utf-8") as f:
    content = f.read()

assert content == expected, f"Output mismatch!"
assert "\n" not in content, "Output contains newlines!"
assert len(content) == len(expected), f"Length mismatch: {len(content)} vs {len(expected)}"
print(f"PASS: Output file is correct (no trailing newline, length {len(content)})")

# Test 3: Length check
assert 1 <= len(content) <= 199, f"Length {len(content)} outside 1-199 range"
print(f"PASS: Length is within 1-199 constraint")

# Cleanup
os.unlink(output_path)
print("\nAll verification checks passed!")
#!/usr/bin/env python3
"""Unittest cases for main.py."""

import unittest
import os
import tempfile

from main import write_entry


class TestMakeFunEntry(unittest.TestCase):
    """Tests for the MakeFun competition entry writer."""

    def test_default_output_path(self) -> None:
        """With no arguments, write to default /output/entry.txt."""
        write_entry("/output/entry.txt")
        self.assertTrue(os.path.exists("/output/entry.txt"))

    def test_custom_output_path(self) -> None:
        """With a custom output path, write to that path."""
        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".txt", delete=False, encoding="utf-8"
        ) as tmp:
            tmp_path = tmp.name
        try:
            write_entry(tmp_path)
            self.assertTrue(os.path.exists(tmp_path))
        finally:
            os.unlink(tmp_path)

    def test_output_no_trailing_newline(self) -> None:
        """Output file must have no trailing newline."""
        write_entry("/output/entry.txt")
        with open("/output/entry.txt", "r", encoding="utf-8") as f:
            content = f.read()
        self.assertNotIn("\n", content)

    def test_output_exact_answer(self) -> None:
        """Output must be the exact ANSWER string."""
        write_entry("/output/entry.txt")
        with open("/output/entry.txt", "r", encoding="utf-8") as f:
            content = f.read()
        expected = "Santa left it out for himself, so I ate it to save him the calories he'd been blaming on the reindeer."
        self.assertEqual(content, expected)

    def test_output_single_line(self) -> None:
        """Output must be a single line (no newlines at all)."""
        write_entry("/output/entry.txt")
        with open("/output/entry.txt", "r", encoding="utf-8") as f:
            content = f.read()
        self.assertEqual(content.count("\n"), 0)

    def test_output_length(self) -> None:
        """Output length must be within 1-199 constraint."""
        write_entry("/output/entry.txt")
        with open("/output/entry.txt", "r", encoding="utf-8") as f:
            content = f.read()
        self.assertGreaterEqual(len(content), 1)
        self.assertLessEqual(len(content), 199)


if __name__ == "__main__":
    unittest.main()
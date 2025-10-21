"""Tests for get_file_content function."""

import tempfile
import unittest
from pathlib import Path

from functions.get_file_content import get_file_content
from config import MAX_CHARS


class TestGetFileContent(unittest.TestCase):
    """Test cases for get_file_content function."""

    def setUp(self):
        """Set up test fixtures."""
        self.test_dir = tempfile.mkdtemp()
        self.test_file = Path(self.test_dir) / "test.txt"
        self.test_file.write_text("Hello, World!")

    def tearDown(self):
        """Clean up test fixtures."""
        import shutil
        shutil.rmtree(self.test_dir, ignore_errors=True)

    def test_read_existing_file(self):
        """Test reading an existing file."""
        result = get_file_content(self.test_dir, "test.txt")

        self.assertEqual(result, "Hello, World!")

    def test_read_nonexistent_file(self):
        """Test reading a non-existent file."""
        result = get_file_content(self.test_dir, "nonexistent.txt")

        self.assertIn("Error", result)
        self.assertIn("File not found", result)

    def test_path_traversal_protection(self):
        """Test that path traversal attacks are prevented."""
        result = get_file_content(self.test_dir, "../etc/passwd")

        self.assertIn("Error", result)
        self.assertIn("outside the permitted working directory", result)

    def test_read_large_file_truncation(self):
        """Test that large files are truncated to MAX_CHARS."""
        # Create a file larger than MAX_CHARS
        large_content = "x" * (MAX_CHARS + 100)
        large_file = Path(self.test_dir) / "large.txt"
        large_file.write_text(large_content)

        result = get_file_content(self.test_dir, "large.txt")

        # Should be truncated to MAX_CHARS
        self.assertEqual(len(result), MAX_CHARS)

    def test_read_empty_file(self):
        """Test reading an empty file."""
        empty_file = Path(self.test_dir) / "empty.txt"
        empty_file.write_text("")

        result = get_file_content(self.test_dir, "empty.txt")

        self.assertEqual(result, "")

    def test_read_file_with_unicode(self):
        """Test reading a file with unicode characters."""
        unicode_file = Path(self.test_dir) / "unicode.txt"
        unicode_file.write_text("Hello 世界 🌍")

        result = get_file_content(self.test_dir, "unicode.txt")

        self.assertEqual(result, "Hello 世界 🌍")

    def test_read_directory_error(self):
        """Test error when trying to read a directory."""
        subdir = Path(self.test_dir) / "subdir"
        subdir.mkdir()

        result = get_file_content(self.test_dir, "subdir")

        self.assertIn("Error", result)


if __name__ == "__main__":
    unittest.main()

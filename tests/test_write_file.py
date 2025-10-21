"""Tests for write_file function."""

import tempfile
import unittest
from pathlib import Path

from functions.write_file import write_file


class TestWriteFile(unittest.TestCase):
    """Test cases for write_file function."""

    def setUp(self):
        """Set up test fixtures."""
        self.test_dir = tempfile.mkdtemp()

    def tearDown(self):
        """Clean up test fixtures."""
        import shutil
        shutil.rmtree(self.test_dir, ignore_errors=True)

    def test_write_new_file(self):
        """Test writing a new file."""
        result = write_file(self.test_dir, "new_file.txt", "test content")

        self.assertIn("Successfully wrote", result)
        self.assertIn("new_file.txt", result)

        # Verify file was created
        file_path = Path(self.test_dir) / "new_file.txt"
        self.assertTrue(file_path.exists())
        self.assertEqual(file_path.read_text(), "test content")

    def test_overwrite_existing_file(self):
        """Test overwriting an existing file."""
        file_path = Path(self.test_dir) / "existing.txt"
        file_path.write_text("old content")

        result = write_file(self.test_dir, "existing.txt", "new content")

        self.assertIn("Successfully wrote", result)
        self.assertEqual(file_path.read_text(), "new content")

    def test_create_nested_directories(self):
        """Test creating nested directories automatically."""
        result = write_file(
            self.test_dir, "sub/nested/deep/file.txt", "nested content"
        )

        self.assertIn("Successfully wrote", result)

        # Verify nested file was created
        file_path = Path(self.test_dir) / "sub" / "nested" / "deep" / "file.txt"
        self.assertTrue(file_path.exists())
        self.assertEqual(file_path.read_text(), "nested content")

    def test_path_traversal_protection(self):
        """Test that path traversal attacks are prevented."""
        result = write_file(self.test_dir, "../escape.txt", "malicious")

        self.assertIn("Error", result)
        self.assertIn("outside the permitted working directory", result)

    def test_write_empty_content(self):
        """Test writing empty content."""
        result = write_file(self.test_dir, "empty.txt", "")

        self.assertIn("Successfully wrote", result)
        file_path = Path(self.test_dir) / "empty.txt"
        self.assertEqual(file_path.read_text(), "")

    def test_write_unicode_content(self):
        """Test writing unicode content."""
        content = "Hello 世界 🌍"
        result = write_file(self.test_dir, "unicode.txt", content)

        self.assertIn("Successfully wrote", result)
        file_path = Path(self.test_dir) / "unicode.txt"
        self.assertEqual(file_path.read_text(), content)

    def test_write_multiline_content(self):
        """Test writing multiline content."""
        content = "Line 1\nLine 2\nLine 3"
        result = write_file(self.test_dir, "multiline.txt", content)

        self.assertIn("Successfully wrote", result)
        file_path = Path(self.test_dir) / "multiline.txt"
        self.assertEqual(file_path.read_text(), content)

    def test_character_count_in_result(self):
        """Test that result includes character count."""
        content = "12345"
        result = write_file(self.test_dir, "counted.txt", content)

        self.assertIn("5 characters written", result)


if __name__ == "__main__":
    unittest.main()

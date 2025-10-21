"""Tests for get_files_info function."""

import os
import tempfile
import unittest
from pathlib import Path

from functions.get_files_info import get_files_info, _format_path_info


class TestGetFilesInfo(unittest.TestCase):
    """Test cases for get_files_info function."""

    def setUp(self):
        """Set up test fixtures."""
        # Create a temporary directory for testing
        self.test_dir = tempfile.mkdtemp()

        # Create test files and directories
        (Path(self.test_dir) / "file1.txt").write_text("content1")
        (Path(self.test_dir) / "file2.py").write_text("content2")
        (Path(self.test_dir) / "subdir").mkdir()
        (Path(self.test_dir) / "subdir" / "nested.txt").write_text("nested")

    def tearDown(self):
        """Clean up test fixtures."""
        import shutil
        shutil.rmtree(self.test_dir, ignore_errors=True)

    def test_list_current_directory(self):
        """Test listing files in current directory."""
        result = get_files_info(self.test_dir, ".")

        # Check that all created files are listed
        self.assertIn("file1.txt", result)
        self.assertIn("file2.py", result)
        self.assertIn("subdir", result)
        self.assertIn("is_dir=True", result)
        self.assertIn("is_dir=False", result)

    def test_list_subdirectory(self):
        """Test listing files in a subdirectory."""
        result = get_files_info(self.test_dir, "subdir")

        self.assertIn("nested.txt", result)
        self.assertIn("is_dir=False", result)

    def test_path_traversal_protection(self):
        """Test that path traversal attacks are prevented."""
        result = get_files_info(self.test_dir, "..")

        self.assertIn("Error", result)
        self.assertIn("outside the permitted working directory", result)

    def test_nonexistent_directory(self):
        """Test handling of non-existent directory."""
        result = get_files_info(self.test_dir, "nonexistent")

        self.assertIn("Error", result)

    def test_file_instead_of_directory(self):
        """Test error when trying to list a file as directory."""
        result = get_files_info(self.test_dir, "file1.txt")

        self.assertIn("Error", result)
        self.assertIn("not a directory", result)

    def test_format_path_info(self):
        """Test the path info formatting function."""
        test_file = Path(self.test_dir) / "file1.txt"
        result = _format_path_info(str(test_file))

        self.assertIn("file1.txt", result)
        self.assertIn("file_size=", result)
        self.assertIn("is_dir=False", result)


class TestGetFilesInfoCalculator(unittest.TestCase):
    """Test cases specific to calculator directory."""

    def test_calculator_dot(self):
        """Test listing calculator directory."""
        if not os.path.exists("calculator"):
            self.skipTest("Calculator directory not found")

        result = get_files_info("calculator", ".")

        # Should list files without errors
        self.assertIsInstance(result, str)
        self.assertNotIn("Error", result)


if __name__ == "__main__":
    unittest.main()

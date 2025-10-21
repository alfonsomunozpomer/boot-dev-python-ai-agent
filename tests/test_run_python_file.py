"""Tests for run_python_file function."""

import tempfile
import unittest
from pathlib import Path

from functions.run_python_file import run_python_file


class TestRunPythonFile(unittest.TestCase):
    """Test cases for run_python_file function."""

    def setUp(self):
        """Set up test fixtures."""
        self.test_dir = tempfile.mkdtemp()

    def tearDown(self):
        """Clean up test fixtures."""
        import shutil
        shutil.rmtree(self.test_dir, ignore_errors=True)

    def test_run_simple_script(self):
        """Test running a simple Python script."""
        script = Path(self.test_dir) / "hello.py"
        script.write_text('print("Hello, World!")')

        result = run_python_file(self.test_dir, "hello.py")

        self.assertIn("STDOUT:", result)
        self.assertIn("Hello, World!", result)

    def test_run_script_with_args(self):
        """Test running a script with command-line arguments."""
        script = Path(self.test_dir) / "args.py"
        script.write_text(
            """
import sys
for arg in sys.argv[1:]:
    print(arg)
"""
        )

        result = run_python_file(self.test_dir, "args.py", ["arg1", "arg2"])

        self.assertIn("arg1", result)
        self.assertIn("arg2", result)

    def test_run_script_with_error(self):
        """Test running a script that produces an error."""
        script = Path(self.test_dir) / "error.py"
        script.write_text('raise ValueError("Test error")')

        result = run_python_file(self.test_dir, "error.py")

        self.assertIn("STDERR:", result)
        self.assertIn("ValueError", result)
        self.assertIn("Process exited with code 1", result)

    def test_run_nonexistent_file(self):
        """Test running a non-existent file."""
        result = run_python_file(self.test_dir, "nonexistent.py")

        self.assertIn("Error", result)
        self.assertIn("not found", result)

    def test_run_non_python_file(self):
        """Test error when trying to run a non-Python file."""
        text_file = Path(self.test_dir) / "test.txt"
        text_file.write_text("Not Python")

        result = run_python_file(self.test_dir, "test.txt")

        self.assertIn("Error", result)
        self.assertIn("not a Python file", result)

    def test_path_traversal_protection(self):
        """Test that path traversal attacks are prevented."""
        result = run_python_file(self.test_dir, "../etc/passwd")

        self.assertIn("Error", result)
        self.assertIn("outside the permitted working directory", result)

    def test_script_with_no_output(self):
        """Test running a script with no output."""
        script = Path(self.test_dir) / "silent.py"
        script.write_text("x = 1 + 1")

        result = run_python_file(self.test_dir, "silent.py")

        self.assertIn("No output produced", result)

    def test_script_with_stderr_only(self):
        """Test script that writes to stderr."""
        script = Path(self.test_dir) / "stderr.py"
        script.write_text(
            """
import sys
sys.stderr.write("Error message\\n")
"""
        )

        result = run_python_file(self.test_dir, "stderr.py")

        self.assertIn("STDERR:", result)
        self.assertIn("Error message", result)

    def test_script_success_exit_code(self):
        """Test script with successful exit (exit code 0)."""
        script = Path(self.test_dir) / "success.py"
        script.write_text('print("Success")')

        result = run_python_file(self.test_dir, "success.py")

        # Should not mention exit code for successful runs
        self.assertNotIn("Process exited with code", result)

    def test_script_with_custom_exit_code(self):
        """Test script with custom exit code."""
        script = Path(self.test_dir) / "exit_code.py"
        script.write_text(
            """
import sys
sys.exit(42)
"""
        )

        result = run_python_file(self.test_dir, "exit_code.py")

        self.assertIn("Process exited with code 42", result)


if __name__ == "__main__":
    unittest.main()

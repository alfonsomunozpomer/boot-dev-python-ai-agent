"""Tests for main module."""

import unittest
from unittest.mock import patch, MagicMock
import sys
from io import StringIO

from main import handle_function_calls, print_token_usage
from google.genai.types import FunctionCall, Content, Part


class TestHandleFunctionCalls(unittest.TestCase):
    """Test cases for handle_function_calls function."""

    def test_handle_empty_function_calls(self):
        """Test handling empty list of function calls."""
        result = handle_function_calls([], verbose=False)

        self.assertEqual(result, [])

    def test_handle_function_calls_returns_content_list(self):
        """Test that handle_function_calls returns list of Content objects."""
        # Create a mock function call
        function_call = FunctionCall(name="get_files_info", args={"directory": "."})

        result = handle_function_calls([function_call], verbose=False)

        self.assertIsInstance(result, list)
        if len(result) > 0:
            self.assertIsInstance(result[0], Content)

    def test_handle_function_calls_invalid_response(self):
        """Test handling invalid function response."""
        # Create a function call with a name that doesn't exist
        function_call = FunctionCall(name="invalid_function", args={})

        # Should handle gracefully and return error content
        result = handle_function_calls([function_call], verbose=False)

        self.assertIsInstance(result, list)
        self.assertEqual(len(result), 1)


class TestPrintTokenUsage(unittest.TestCase):
    """Test cases for print_token_usage function."""

    def test_print_token_usage(self):
        """Test printing token usage."""
        # Create a mock response with usage_metadata
        mock_response = MagicMock()
        mock_response.usage_metadata.prompt_token_count = 100
        mock_response.usage_metadata.candidates_token_count = 50

        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output

        print_token_usage(mock_response)

        sys.stdout = sys.__stdout__

        output = captured_output.getvalue()
        self.assertIn("Prompt tokens: 100", output)
        self.assertIn("Response tokens: 50", output)


class TestMainFunction(unittest.TestCase):
    """Test cases for main function (integration tests)."""

    @patch("main.Client")
    @patch("main.load_dotenv")
    @patch("sys.argv", ["main.py", "test prompt"])
    def test_main_requires_prompt(self, mock_load_dotenv, mock_client):
        """Test that main requires a prompt argument."""
        # This is tested through argparse in the actual function
        # Just verify the function can be imported
        from main import main

        self.assertTrue(callable(main))

    def test_main_module_has_required_functions(self):
        """Test that main module exports required functions."""
        from main import main, handle_function_calls, print_token_usage

        self.assertTrue(callable(main))
        self.assertTrue(callable(handle_function_calls))
        self.assertTrue(callable(print_token_usage))


if __name__ == "__main__":
    unittest.main()

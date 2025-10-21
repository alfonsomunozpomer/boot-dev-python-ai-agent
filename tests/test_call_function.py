"""Tests for call_function module."""

import unittest
from unittest.mock import MagicMock

from google.genai.types import FunctionCall
from call_function import call_function, function_dict, available_functions


class TestCallFunction(unittest.TestCase):
    """Test cases for call_function module."""

    def test_available_functions_structure(self):
        """Test that available_functions has the correct structure."""
        self.assertIsNotNone(available_functions)
        self.assertTrue(hasattr(available_functions, "function_declarations"))
        self.assertEqual(len(available_functions.function_declarations), 4)

    def test_function_dict_has_all_functions(self):
        """Test that function_dict contains all expected functions."""
        expected_functions = [
            "get_files_info",
            "get_file_content",
            "write_file",
            "run_python_file",
        ]

        for func_name in expected_functions:
            self.assertIn(func_name, function_dict)
            self.assertTrue(callable(function_dict[func_name]))

    def test_call_unknown_function(self):
        """Test calling an unknown function."""
        function_call = FunctionCall(name="unknown_function", args={})

        result = call_function(function_call, verbose=False)

        self.assertEqual(result.role, "tool")
        self.assertTrue(len(result.parts) > 0)
        # Check that the response contains an error
        response = result.parts[0].function_response
        self.assertIn("error", response.response)
        self.assertIn("Unknown function", response.response["error"])

    def test_call_get_files_info(self):
        """Test calling get_files_info through call_function."""
        function_call = FunctionCall(name="get_files_info", args={"directory": "."})

        result = call_function(function_call, verbose=False)

        self.assertEqual(result.role, "tool")
        self.assertTrue(len(result.parts) > 0)
        # Check that we got a result (not an error)
        response = result.parts[0].function_response
        self.assertIn("result", response.response)

    def test_verbose_output(self):
        """Test that verbose mode affects output (basic test)."""
        function_call = FunctionCall(name="get_files_info", args={"directory": "."})

        # Should not raise an error
        result = call_function(function_call, verbose=True)
        self.assertIsNotNone(result)


if __name__ == "__main__":
    unittest.main()

"""Tests for config module."""

import unittest
from config import MAX_CHARS, MAX_AGENT_LOOP_COUNT


class TestConfig(unittest.TestCase):
    """Test cases for configuration constants."""

    def test_max_chars_is_positive(self):
        """Test that MAX_CHARS is a positive integer."""
        self.assertIsInstance(MAX_CHARS, int)
        self.assertGreater(MAX_CHARS, 0)

    def test_max_agent_loop_count_is_positive(self):
        """Test that MAX_AGENT_LOOP_COUNT is a positive integer."""
        self.assertIsInstance(MAX_AGENT_LOOP_COUNT, int)
        self.assertGreater(MAX_AGENT_LOOP_COUNT, 0)

    def test_max_chars_value(self):
        """Test that MAX_CHARS has expected value."""
        self.assertEqual(MAX_CHARS, 10_000)

    def test_max_agent_loop_count_value(self):
        """Test that MAX_AGENT_LOOP_COUNT has expected value."""
        self.assertEqual(MAX_AGENT_LOOP_COUNT, 20)


if __name__ == "__main__":
    unittest.main()

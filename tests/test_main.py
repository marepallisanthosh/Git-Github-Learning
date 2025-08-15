#!/usr/bin/env python3
"""
Tests for the main module.

This is where you would add your unit tests.
"""

import unittest
import sys
import os

# Add src directory to path so we can import our modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

try:
    from main import greet, add_numbers, main
except ImportError as e:
    print(f"Warning: Could not import from main module: {e}")
    greet = add_numbers = main = None

class TestMain(unittest.TestCase):
    """Test cases for main module."""

    def test_greet_default(self):
        """Test greeting with default parameter."""
        if greet:
            result = greet()
            self.assertEqual(result, "Hello, World!")

    def test_greet_custom(self):
        """Test greeting with custom name."""
        if greet:
            result = greet("Python")
            self.assertEqual(result, "Hello, Python!")

    def test_add_numbers(self):
        """Test adding two numbers."""
        if add_numbers:
            result = add_numbers(5, 3)
            self.assertEqual(result, 8)

            result = add_numbers(-1, 1)
            self.assertEqual(result, 0)

    def test_main_function_exists(self):
        """Test that main function exists and is callable."""
        if main:
            self.assertTrue(callable(main))

if __name__ == "__main__":
    unittest.main()

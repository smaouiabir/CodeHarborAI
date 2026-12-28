# test_codeharborai.py
"""
Tests for CodeHarborAI module.
"""

import unittest
from codeharborai import CodeHarborAI

class TestCodeHarborAI(unittest.TestCase):
    """Test cases for CodeHarborAI class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = CodeHarborAI()
        self.assertIsInstance(instance, CodeHarborAI)
        
    def test_run_method(self):
        """Test the run method."""
        instance = CodeHarborAI()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()

# test_nimnaan.py
"""
Tests for NimNaan module.
"""

import unittest
from nimnaan import NimNaan

class TestNimNaan(unittest.TestCase):
    """Test cases for NimNaan class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = NimNaan()
        self.assertIsInstance(instance, NimNaan)
        
    def test_run_method(self):
        """Test the run method."""
        instance = NimNaan()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()

# test_vlangvermicelli.py
"""
Tests for VlangVermicelli module.
"""

import unittest
from vlangvermicelli import VlangVermicelli

class TestVlangVermicelli(unittest.TestCase):
    """Test cases for VlangVermicelli class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = VlangVermicelli()
        self.assertIsInstance(instance, VlangVermicelli)
        
    def test_run_method(self):
        """Test the run method."""
        instance = VlangVermicelli()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()

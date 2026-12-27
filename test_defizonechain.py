# test_defizonechain.py
"""
Tests for DeFiZoneChain module.
"""

import unittest
from defizonechain import DeFiZoneChain

class TestDeFiZoneChain(unittest.TestCase):
    """Test cases for DeFiZoneChain class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = DeFiZoneChain()
        self.assertIsInstance(instance, DeFiZoneChain)
        
    def test_run_method(self):
        """Test the run method."""
        instance = DeFiZoneChain()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()

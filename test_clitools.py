# test_clitools.py
"""
Tests for cli-tools module.
"""

import unittest
from clitools import cli-tools

class Testcli-tools(unittest.TestCase):
    """Test cases for cli-tools class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = cli-tools()
        self.assertIsInstance(instance, cli-tools)
        
    def test_run_method(self):
        """Test the run method."""
        instance = cli-tools()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()

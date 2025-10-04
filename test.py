#!/usr/bin/env python3
"""
Test script for Text Summarization project
"""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_imports():
    """Test that all modules can be imported"""
    try:
        from textSummarizer.logging import logger
        from textSummarizer.entity import DataIngestionConfig
        from textSummarizer.utils.common import read_yaml
        print("All imports successful")
        return True
    except Exception as e:
        print(f"Import error: {e}")
        return False

if __name__ == "__main__":
    test_imports()

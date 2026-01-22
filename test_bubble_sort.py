#!/usr/bin/env python3
"""
Unit tests for bubble sort implementation.
"""

import unittest
from bubble_sort import BubbleSort, bubble_sort_simple


class TestBubbleSort(unittest.TestCase):
    """Test cases for bubble sort implementation."""
    
    def test_basic_sorting(self):
        """Test basic sorting functionality."""
        arr = [64, 34, 25, 12, 22, 11, 90]
        expected = [11, 12, 22, 25, 34, 64, 90]
        
        sorter = BubbleSort(arr, visualize=False)
        result = sorter.sort()
        
        self.assertEqual(result, expected)
    
    def test_already_sorted(self):
        """Test with already sorted array."""
        arr = [1, 2, 3, 4, 5]
        expected = [1, 2, 3, 4, 5]
        
        sorter = BubbleSort(arr, visualize=False)
        result = sorter.sort()
        
        self.assertEqual(result, expected)
        # Should have minimal swaps
        self.assertEqual(sorter.swaps, 0)
    
    def test_reverse_sorted(self):
        """Test with reverse sorted array (worst case)."""
        arr = [5, 4, 3, 2, 1]
        expected = [1, 2, 3, 4, 5]
        
        sorter = BubbleSort(arr, visualize=False)
        result = sorter.sort()
        
        self.assertEqual(result, expected)
    
    def test_single_element(self):
        """Test with single element array."""
        arr = [42]
        expected = [42]
        
        sorter = BubbleSort(arr, visualize=False)
        result = sorter.sort()
        
        self.assertEqual(result, expected)
    
    def test_two_elements(self):
        """Test with two elements."""
        arr = [2, 1]
        expected = [1, 2]
        
        sorter = BubbleSort(arr, visualize=False)
        result = sorter.sort()
        
        self.assertEqual(result, expected)
    
    def test_duplicates(self):
        """Test with duplicate elements."""
        arr = [5, 2, 8, 2, 9, 1, 5]
        expected = [1, 2, 2, 5, 5, 8, 9]
        
        sorter = BubbleSort(arr, visualize=False)
        result = sorter.sort()
        
        self.assertEqual(result, expected)
    
    def test_all_same(self):
        """Test with all identical elements."""
        arr = [7, 7, 7, 7, 7]
        expected = [7, 7, 7, 7, 7]
        
        sorter = BubbleSort(arr, visualize=False)
        result = sorter.sort()
        
        self.assertEqual(result, expected)
        self.assertEqual(sorter.swaps, 0)
    
    def test_negative_numbers(self):
        """Test with negative numbers."""
        arr = [3, -1, 4, -5, 2, 0]
        expected = [-5, -1, 0, 2, 3, 4]
        
        sorter = BubbleSort(arr, visualize=False)
        result = sorter.sort()
        
        self.assertEqual(result, expected)
    
    def test_empty_array(self):
        """Test with empty array."""
        arr = []
        expected = []
        
        sorter = BubbleSort(arr, visualize=False)
        result = sorter.sort()
        
        self.assertEqual(result, expected)
    
    def test_large_numbers(self):
        """Test with large numbers."""
        arr = [1000000, 500, 999999, 1, 750000]
        expected = [1, 500, 750000, 999999, 1000000]
        
        sorter = BubbleSort(arr, visualize=False)
        result = sorter.sort()
        
        self.assertEqual(result, expected)
    
    def test_simple_function(self):
        """Test the simple bubble sort function."""
        arr = [64, 34, 25, 12, 22, 11, 90]
        expected = [11, 12, 22, 25, 34, 64, 90]
        
        result = bubble_sort_simple(arr)
        
        self.assertEqual(result, expected)
        # Ensure original array is not modified
        self.assertEqual(arr, [64, 34, 25, 12, 22, 11, 90])
    
    def test_original_array_unchanged(self):
        """Test that original array is not modified."""
        arr = [5, 2, 8, 1, 9]
        original = arr.copy()
        
        sorter = BubbleSort(arr, visualize=False)
        result = sorter.sort()
        
        # Original array should remain unchanged
        self.assertEqual(arr, original)
    
    def test_statistics_tracking(self):
        """Test that statistics are tracked correctly."""
        arr = [3, 2, 1]
        
        sorter = BubbleSort(arr, visualize=False)
        result = sorter.sort()
        
        # Should have made comparisons and swaps
        self.assertGreater(sorter.comparisons, 0)
        self.assertGreater(sorter.swaps, 0)


if __name__ == "__main__":
    unittest.main()

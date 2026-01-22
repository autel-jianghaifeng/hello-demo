#!/usr/bin/env python3
"""
Bubble Sort Demo
A comprehensive demonstration of the bubble sort algorithm with visualization.
"""

import time
import random
from typing import List, Tuple


class BubbleSort:
    """
    Bubble Sort implementation with step-by-step visualization.
    """
    
    def __init__(self, arr: List[int], visualize: bool = True, delay: float = 0.1):
        """
        Initialize the BubbleSort object.
        
        Args:
            arr: List of integers to sort
            visualize: Whether to show step-by-step visualization
            delay: Delay between visualization steps (in seconds)
        """
        self.original_arr = arr.copy()
        self.arr = arr.copy()
        self.visualize = visualize
        self.delay = delay
        self.comparisons = 0
        self.swaps = 0
    
    def sort(self) -> List[int]:
        """
        Perform bubble sort on the array.
        
        Returns:
            Sorted array
        """
        n = len(self.arr)
        
        if self.visualize:
            print(f"\n{'='*60}")
            print("BUBBLE SORT VISUALIZATION")
            print(f"{'='*60}")
            print(f"Original array: {self.original_arr}")
            print(f"Array length: {n}")
            print(f"{'='*60}\n")
        
        # Outer loop for each pass
        for i in range(n):
            swapped = False
            
            if self.visualize:
                print(f"Pass {i + 1}:")
                print(f"  Current array: {self.arr}")
            
            # Inner loop for comparisons
            for j in range(0, n - i - 1):
                self.comparisons += 1
                
                if self.visualize:
                    self._visualize_comparison(j, j + 1)
                    time.sleep(self.delay)
                
                # Compare adjacent elements
                if self.arr[j] > self.arr[j + 1]:
                    # Swap if they're in wrong order
                    self.arr[j], self.arr[j + 1] = self.arr[j + 1], self.arr[j]
                    self.swaps += 1
                    swapped = True
                    
                    if self.visualize:
                        print(f"    → Swapped {self.arr[j + 1]} and {self.arr[j]}")
            
            if self.visualize:
                print(f"  After pass {i + 1}: {self.arr}")
                print(f"  Largest element ({self.arr[n - i - 1]}) is now in position {n - i - 1}")
                print()
            
            # Optimization: if no swaps occurred, array is sorted
            if not swapped:
                if self.visualize:
                    print(f"  No swaps in this pass - array is sorted!")
                break
        
        if self.visualize:
            self._print_summary()
        
        return self.arr
    
    def _visualize_comparison(self, idx1: int, idx2: int):
        """
        Visualize the comparison of two elements.
        
        Args:
            idx1: Index of first element
            idx2: Index of second element
        """
        visual = "  "
        for i, val in enumerate(self.arr):
            if i == idx1:
                visual += f"[{val}] "
            elif i == idx2:
                visual += f"[{val}] "
            else:
                visual += f" {val}  "
        
        comparison_result = ">" if self.arr[idx1] > self.arr[idx2] else "<="
        print(f"    Comparing: {self.arr[idx1]} {comparison_result} {self.arr[idx2]}")
    
    def _print_summary(self):
        """Print summary statistics of the sorting process."""
        print(f"{'='*60}")
        print("SORTING COMPLETE!")
        print(f"{'='*60}")
        print(f"Original array:  {self.original_arr}")
        print(f"Sorted array:    {self.arr}")
        print(f"Total comparisons: {self.comparisons}")
        print(f"Total swaps:       {self.swaps}")
        print(f"{'='*60}\n")


def bubble_sort_simple(arr: List[int]) -> List[int]:
    """
    Simple bubble sort implementation without visualization.
    
    Args:
        arr: List of integers to sort
    
    Returns:
        Sorted array
    """
    arr = arr.copy()
    n = len(arr)
    
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        
        # Optimization: break if no swaps occurred
        if not swapped:
            break
    
    return arr


def demo_basic():
    """Demonstrate basic bubble sort with a small array."""
    print("\n" + "="*60)
    print("DEMO 1: Basic Bubble Sort")
    print("="*60)
    
    arr = [64, 34, 25, 12, 22, 11, 90]
    sorter = BubbleSort(arr, visualize=True, delay=0.3)
    sorted_arr = sorter.sort()


def demo_already_sorted():
    """Demonstrate bubble sort on an already sorted array."""
    print("\n" + "="*60)
    print("DEMO 2: Already Sorted Array (Best Case)")
    print("="*60)
    
    arr = [1, 2, 3, 4, 5, 6, 7]
    sorter = BubbleSort(arr, visualize=True, delay=0.2)
    sorted_arr = sorter.sort()


def demo_reverse_sorted():
    """Demonstrate bubble sort on a reverse sorted array."""
    print("\n" + "="*60)
    print("DEMO 3: Reverse Sorted Array (Worst Case)")
    print("="*60)
    
    arr = [9, 8, 7, 6, 5, 4, 3, 2, 1]
    sorter = BubbleSort(arr, visualize=True, delay=0.1)
    sorted_arr = sorter.sort()


def demo_random():
    """Demonstrate bubble sort on a random array."""
    print("\n" + "="*60)
    print("DEMO 4: Random Array")
    print("="*60)
    
    arr = random.sample(range(1, 50), 10)
    sorter = BubbleSort(arr, visualize=True, delay=0.2)
    sorted_arr = sorter.sort()


def demo_performance():
    """Demonstrate performance comparison of different array sizes."""
    print("\n" + "="*60)
    print("DEMO 5: Performance Comparison")
    print("="*60)
    
    sizes = [10, 50, 100, 500, 1000]
    
    print("\nSorting random arrays of different sizes (without visualization):\n")
    print(f"{'Size':<10} {'Time (seconds)':<20} {'Comparisons':<15} {'Swaps':<10}")
    print("-" * 60)
    
    for size in sizes:
        arr = random.sample(range(1, size * 10), size)
        
        start_time = time.time()
        sorter = BubbleSort(arr, visualize=False)
        sorted_arr = sorter.sort()
        end_time = time.time()
        
        elapsed = end_time - start_time
        print(f"{size:<10} {elapsed:<20.6f} {sorter.comparisons:<15} {sorter.swaps:<10}")
    
    print()


def main():
    """Run all bubble sort demonstrations."""
    print("\n" + "#"*60)
    print("#" + " "*58 + "#")
    print("#" + " "*15 + "BUBBLE SORT DEMONSTRATION" + " "*18 + "#")
    print("#" + " "*58 + "#")
    print("#"*60)
    
    print("\nBubble Sort is a simple sorting algorithm that repeatedly")
    print("steps through the list, compares adjacent elements, and swaps")
    print("them if they are in the wrong order.")
    print("\nTime Complexity:")
    print("  - Best Case:    O(n)   - when array is already sorted")
    print("  - Average Case: O(n²)  - random order")
    print("  - Worst Case:   O(n²)  - when array is reverse sorted")
    print("\nSpace Complexity: O(1) - sorts in place")
    
    # Run demos
    demo_basic()
    demo_already_sorted()
    demo_reverse_sorted()
    demo_random()
    demo_performance()
    
    print("\n" + "#"*60)
    print("# All demonstrations completed!")
    print("#"*60 + "\n")


if __name__ == "__main__":
    main()

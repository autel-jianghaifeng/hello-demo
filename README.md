# Bubble Sort Demo

A comprehensive demonstration of the bubble sort algorithm with step-by-step visualization and performance analysis.

## Overview

This project provides an interactive and educational implementation of the bubble sort algorithm, including:

- **Visual step-by-step sorting** - Watch the algorithm work in real-time
- **Performance statistics** - Track comparisons and swaps
- **Multiple demonstrations** - See best, worst, and average cases
- **Comprehensive tests** - Full test suite included
- **Clean, documented code** - Easy to understand and modify

## What is Bubble Sort?

Bubble Sort is a simple sorting algorithm that repeatedly steps through the list, compares adjacent elements, and swaps them if they are in the wrong order. The algorithm gets its name because smaller elements "bubble" to the top of the list.

### Complexity

- **Time Complexity:**
  - Best Case: O(n) - when array is already sorted
  - Average Case: O(n²) - random order
  - Worst Case: O(n²) - when array is reverse sorted
- **Space Complexity:** O(1) - sorts in place

## Features

### 1. Visual Bubble Sort Class
The `BubbleSort` class provides detailed visualization of the sorting process:
- Shows each comparison and swap
- Tracks statistics (comparisons, swaps)
- Configurable delay for visualization speed
- Preserves original array

### 2. Simple Function
A lightweight `bubble_sort_simple()` function for quick sorting without visualization.

### 3. Multiple Demonstrations
- **Basic Demo** - Standard unsorted array
- **Best Case** - Already sorted array
- **Worst Case** - Reverse sorted array
- **Random Array** - Random numbers
- **Performance Comparison** - Benchmark different array sizes

## Usage

### Run the Full Demo

```bash
python bubble_sort.py
```

This will run all demonstrations showing:
- Step-by-step visualization of the sorting process
- Performance comparisons across different array sizes
- Best, worst, and average case scenarios

### Use in Your Code

```python
from bubble_sort import BubbleSort, bubble_sort_simple

# With visualization
arr = [64, 34, 25, 12, 22, 11, 90]
sorter = BubbleSort(arr, visualize=True, delay=0.3)
sorted_arr = sorter.sort()
print(f"Comparisons: {sorter.comparisons}, Swaps: {sorter.swaps}")

# Simple sorting without visualization
arr = [5, 2, 8, 1, 9]
sorted_arr = bubble_sort_simple(arr)
print(sorted_arr)  # [1, 2, 5, 8, 9]
```

### Run Tests

```bash
python test_bubble_sort.py
```

Or with verbose output:

```bash
python test_bubble_sort.py -v
```

## Examples

### Example 1: Basic Sorting with Visualization

```python
from bubble_sort import BubbleSort

arr = [64, 34, 25, 12, 22, 11, 90]
sorter = BubbleSort(arr, visualize=True, delay=0.3)
sorted_arr = sorter.sort()
```

Output shows each pass, comparison, and swap in detail.

### Example 2: Quick Sort Without Visualization

```python
from bubble_sort import bubble_sort_simple

arr = [5, 2, 8, 1, 9]
sorted_arr = bubble_sort_simple(arr)
print(sorted_arr)  # [1, 2, 5, 8, 9]
```

### Example 3: Performance Analysis

```python
from bubble_sort import BubbleSort
import time

arr = [random.randint(1, 1000) for _ in range(100)]

start = time.time()
sorter = BubbleSort(arr, visualize=False)
sorted_arr = sorter.sort()
elapsed = time.time() - start

print(f"Sorted {len(arr)} elements in {elapsed:.4f} seconds")
print(f"Comparisons: {sorter.comparisons}, Swaps: {sorter.swaps}")
```

## Test Coverage

The test suite includes:
- ✅ Basic sorting functionality
- ✅ Already sorted arrays (best case)
- ✅ Reverse sorted arrays (worst case)
- ✅ Single and two-element arrays
- ✅ Arrays with duplicates
- ✅ Arrays with all identical elements
- ✅ Negative numbers
- ✅ Empty arrays
- ✅ Large numbers
- ✅ Original array preservation
- ✅ Statistics tracking

## Project Structure

```
.
├── README.md              # This file
├── bubble_sort.py         # Main implementation with demos
└── test_bubble_sort.py    # Comprehensive test suite
```

## Requirements

- Python 3.6 or higher
- No external dependencies required (uses only standard library)

## Educational Value

This demo is perfect for:
- Learning how bubble sort works
- Understanding algorithm complexity
- Visualizing sorting algorithms
- Teaching basic sorting concepts
- Comparing algorithm performance

## When to Use Bubble Sort

Bubble sort is best used for:
- **Small datasets** - Simple and easy to implement
- **Nearly sorted data** - Performs well with optimization
- **Educational purposes** - Easy to understand and visualize
- **Memory constraints** - Sorts in place with O(1) space

For larger datasets or production code, consider more efficient algorithms like Quick Sort, Merge Sort, or built-in sorting functions.

## License

This is a demonstration project for educational purposes.

## Contributing

Feel free to fork, modify, and improve this demo!
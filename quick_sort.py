"""
File Name: quick_sort.py
Purpose:
This file demonstrates the Quick Sort algorithm.
Quick Sort selects a pivot element and partitions
the array around the pivot using Divide and Conquer.
"""

def quick_sort(arr):
    # Base case: if array has 0 or 1 element, it is already sorted
    if len(arr) <= 1:
        return arr

    # Choose the last element as pivot
    pivot = arr[-1]

    # Lists to store elements smaller and greater than pivot
    left = []
    right = []

    # Loop through array except pivot
    for i in range(len(arr) - 1):
        if arr[i] <= pivot:
            # Add element to left list
            left.append(arr[i])
        else:
            # Add element to right list
            right.append(arr[i])

    # Recursively sort left and right lists
    return quick_sort(left) + [pivot] + quick_sort(right)


# ---------------- Driver Code ----------------

# Example input array
array = [10, 7, 8, 9, 1, 5]

# Calling quick sort function
sorted_array = quick_sort(array)

# Printing the sorted array
print("Sorted Array using Quick Sort:", sorted_array)

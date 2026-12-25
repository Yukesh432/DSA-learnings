def selection_sort(arr):
    """
    Sorts an array in ascending order using the selection sort algorithm.

    Parameters:
    arr (list): The list of elements to be sorted.

    Returns:
    list: The sorted list.
    """
    n= len(arr)
    for i in range(n):
        # find the minimum element in remaining unsorted array
        min_idx=i
        for j in range(i+1, n):
            if arr[j]<arr[min_idx]:
                min_idx=j
        # swap the found minimum element with the first element
        arr[i], arr[min_idx]= arr[min_idx], arr[i]

    return arr
if __name__ == "__main__":
    # Example usage
    sample_array = [64, 25, 12, 22, 11]
    sorted_array = selection_sort(sample_array)
    print("Sorted array:", sorted_array)
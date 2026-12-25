def insertion_sort(arr):
    """
    Sorts an array using the insertion sort algorithm.

    Parameters:
    arr (list): The list of elements to be sorted.

    Returns:
    list: The sorted list.
    """
    n= len(arr)
    for i in range(1, n):
        key= arr[i]
        j=i-1
        print(f"Current key: {key}, starting to compare with previous elements.")
        breakpoint()  # Debugging breakpoint to inspect variables during execution
        while j>=0 and arr[j]>key:
            print(f"Comparing key {key} with arr[{j}]={arr[j]}")
            print(f"Moving arr[{j}]={arr[j]} to position {j+1}")
            print(j)
            # Move elements of arr[0..i-1], that are greater than key,
            # to one position ahead of their current position
            arr[j+1]= arr[j]
            # Decrement j to continue checking previous elements
            j-=1
            print(f"Decremented j to {j}, current array state: {arr}")

        # Place the key in its correct position
        arr[j+1]= key
        print(f"Inserted key {key} at position {j+1}, current array state: {arr}")
    return arr

if __name__ == "__main__":
    # Example usage
    sample_array = [12, 11, 13, 5, 6]
    sorted_array = insertion_sort(sample_array)
    print("Sorted array:", sorted_array)

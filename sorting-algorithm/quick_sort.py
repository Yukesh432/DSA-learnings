def partition(arr, low, high):
    pivot= arr[high]
    # Initialize the index of the smaller element
    i= low-1
    for j in range(low, high):
        breakpoint()
        if arr[j]<=pivot:
            i= i+1
            arr[i], arr[j]= arr[j], arr[i]
    arr[i+1], arr[high]= arr[high], arr[i+1]
    return i+1

def quick_sort(arr, low, high):
    if low<high:
        pivot_index= partition(arr, low, high)
        quick_sort(arr, low, pivot_index-1)
        quick_sort(arr, pivot_index+1, high)

arr = [8, 3, 1, 7, 0, 10, 2]

quick_sort(arr, 0, len(arr) - 1)

print("Sorted array:", arr)
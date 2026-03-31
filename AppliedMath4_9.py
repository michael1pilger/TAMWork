import random

def partition(arr, low, high):
    # Selecting the pivot element randomly and moving it to the end.
    pivot_index = random.randint(low, high)
    arr[pivot_index], arr[high] = arr[high], arr[pivot_index]
    pivot = arr[high]
    
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

def quickselect(arr, low, high, k):

    if low == high:
        return arr[low]
    
    pivot_index = partition(arr, low, high)
    
    num_elements_low = pivot_index - low + 1
    
    # Recursively find the k-th smallest element.
    if k == num_elements_low:  
        return arr[pivot_index]
    elif k < num_elements_low: 
        return quickselect(arr, low, pivot_index - 1, k)
    else:                      
        return quickselect(arr, pivot_index + 1, high, k - num_elements_low)

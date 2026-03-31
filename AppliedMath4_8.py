def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

def bucket_sort(array, bucket_size=10):
    if len(array) == 0:
        return array

    min_value = min(array)
    max_value = max(array)

    # Initialize buckets
    bucket_count = (max_value - min_value) // bucket_size + 1
    buckets = [[] for _ in range(bucket_count)]

    for i in array:
        buckets[(i - min_value) // bucket_size].append(i)

    # Sort each bucket using insertion sort and extend sorted_array in place
    sorted_array = []
    for bucket in buckets:
        insertion_sort(bucket)
        sorted_array.extend(bucket)

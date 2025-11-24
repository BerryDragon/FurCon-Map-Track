
import random

def quicksort(arr, key=None):
    """Sort using quicksort with random pivot."""
    if len(arr) <= 1:
        return arr[:]
    
    pivot = random.choice(arr)
    pivot_val = key(pivot) if key else pivot

    less = []
    equal = []
    greater = []
    
    for x in arr:
        x_val = key(x) if key else x
        if x_val < pivot_val:
            less.append(x)
        elif x_val == pivot_val:
            equal.append(x)
        else:
            greater.append(x)
    
    return quicksort(less, key) + equal + quicksort(greater, key)

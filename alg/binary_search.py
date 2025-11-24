def binary_search(sorted_list, target, key=None):
    """Looking for the target in the sorted list. O(log n)."""
    lo = 0
    hi = len(sorted_list) - 1
    
    while lo <= hi:
        mid = (lo + hi) // 2
        mid_val = key(sorted_list[mid]) if key else sorted_list[mid]
        target_val = key(target) if key else target
        
        if mid_val == target_val:
            return mid
        elif mid_val < target_val:
            lo = mid + 1
        else:
            hi = mid - 1
    
    return None
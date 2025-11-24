from alg import binary_search, mergesort, quicksort
import random


def test_binary_search_found():
    data = list(range(10))
    assert binary_search(data, 5) == 5


def test_binary_search_not_found():
    data = list(range(10))
    assert binary_search(data, 99) is None


def test_binary_search_empty():
    assert binary_search([], 1) is None


def test_binary_search_single():
    assert binary_search([42], 42) == 0
    assert binary_search([42], 99) is None


def test_binary_search_with_key():
    data = [(1, 'a'), (2, 'b'), (3, 'c'), (4, 'd')]
    idx = binary_search(data, (3, 'c'), key=lambda x: x[0])
    assert idx == 2
    assert data[idx] == (3, 'c')


def test_mergesort_basic():
    data = [5, 2, 8, 1, 9]
    assert mergesort(data) == [1, 2, 5, 8, 9]


def test_mergesort_sorted():
    data = [1, 2, 3, 4, 5]
    assert mergesort(data) == [1, 2, 3, 4, 5]


def test_mergesort_reverse():
    data = [5, 4, 3, 2, 1]
    assert mergesort(data) == [1, 2, 3, 4, 5]


def test_mergesort_duplicates():
    data = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]
    assert mergesort(data) == sorted(data)


def test_mergesort_empty():
    assert mergesort([]) == []


def test_mergesort_single():
    assert mergesort([42]) == [42]


def test_mergesort_stability():
    data = [(1, 'a'), (2, 'b'), (1, 'c'), (2, 'd')]
    result = mergesort(data, key=lambda x: x[0])
    indices = {v: i for i, v in enumerate(result)}
    assert indices[(1, 'a')] < indices[(1, 'c')]
    assert indices[(2, 'b')] < indices[(2, 'd')]


def test_mergesort_large():
    data = [random.randint(0, 1000) for _ in range(100)]
    assert mergesort(data) == sorted(data)


def test_quicksort_basic():
    data = [5, 2, 8, 1, 9]
    result = quicksort(data)
    assert result == [1, 2, 5, 8, 9]


def test_quicksort_sorted():
    data = [1, 2, 3, 4, 5]
    assert quicksort(data) == [1, 2, 3, 4, 5]


def test_quicksort_reverse():
    data = [5, 4, 3, 2, 1]
    assert quicksort(data) == [1, 2, 3, 4, 5]


def test_quicksort_duplicates():
    data = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]
    assert quicksort(data) == sorted(data)


def test_quicksort_empty():
    assert quicksort([]) == []


def test_quicksort_single():
    assert quicksort([42]) == [42]


def test_quicksort_large():
    data = [random.randint(0, 1000) for _ in range(100)]
    result = quicksort(data)
    assert result == sorted(data)
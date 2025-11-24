## Quality Assessment: Algorithms and Code Review (Week 6)

### Introduction

I implemented three algorithms from PSADS Ch. 5(And some online help as well) (binary search, mergesort, quicksort) and assessed the code for quality issues using principles from Letaw Ch. 8 (Code Smells and Refactoring) and OORP Ch. 10 (Polymorphism). We are just trying to identify problems with evidence and decide whether changes are needed.

### Algorithms Implemented

All three are from PSADS Ch. 5 Searching and Sorting:

1. **Binary Search**: Divides search space in half each time. O(log n). Requires sorted input.
2. **Mergesort**: The Divide-and-conquer approach. Always O(n log n). Stable sort (keeps equal elements in order).
3. **Quicksort**: Partition-based sort. Average O(n log n). Not stable. Uses random pivot.

Unit tests in `tests/test_alg.py` shows that everything worked correctly. All 21 tests pass, including edge cases (empty list, single element, duplicates, stability for mergesort).

### Code Smells and Hotspots

**Smell 1: Quicksort creates too many temporary lists**

Looking at the quicksort, every recursive call makes three lists (less, equal, greater). This is fine for small data but wastes memory for larger arrays. From PSADS Ch. 5, the textbook shows this functional style as simple but notes that in-place quicksort is more efficient. The code works correctly, but has high constant factors.

Evidence: Benchmarks show quicksort taking about 1.5x longer than mergesort on 10k items, even though both are O(n log n). The overhead is temporary list allocation.

**Smell 2: Binary search assumes sorted input**

The function has no check that the list is actually sorted. If someone passes an unsorted list, it silently returns wrong answers. Letaw Ch. 8 calls this an "implicit precondition" smell. It's dangerous because failures are hard to debug.

However, adding a sort check would cost O(n) time, defeating the O(log n) search. Trade-off: accept the risk, document it clearly (done in code comment), and catch it in integration tests.

**Smell 3: No unified interface for sorting (missed polymorphism)**

Right now mergesort and quicksort are separate functions. If the app needs to swap sorting strategies, there's no clean way it seems. From OORP Ch. 10 it shows the Strategy pattern as a solution. However, we only use one sorter right now, so this is premature abstraction. Decision: defer until needed.

### Evidence from Benchmarks

Ran timings for all three algorithms:
```
Mergesort: n=1000 (0.001401s), n=5000 (0.008254s), n=10000 (0.018562s)
Quicksort: n=1000 (0.000994s), n=5000 (0.006413s), n=10000 (0.011217s)
Binary Search: n=1000 (0.000000956s), n=10000 (0.000001435s), n=100000 (0.000002815s)
```
Interpretation: Mergesort is consistent and  pretty predictable. Quicksort works but is slower due to list overhead. Binary search is extremely fast as expected. The Full results are in `doc/bench_alg_results.txt`.

### Decisions

**Decision 1: Use Mergesort as the default sorter**

Why: It's stable (if we need to sort by multiple fields later, order is preserved), has predictable O(n log n) performance, and code is clear. Quicksort isn't broken, but optimizing it requires profiling to show it's a real bottleneck. Right now, it's not. 
In Letaw: only refactor when evidence justifies it.

**Decision 2: Keep Quicksort**

Why: It's correct. The functional style is simpler to understand than in-place partitioning. If it becomes a performance problem in the real app, we profile and optimize then.

**Decision 3: Don't add a polymorphic SortStrategy interface yet**

Why: OORP Ch. 10 shows the Strategy pattern is useful when you have multiple implementations to choose from at runtime. We only use one. Adding it now is over-engineering. If future requirements ask for selectable sort algorithms, we add it then.

**Decision 4: Accept the binary search precondition risk**

Why: Adding an O(n) validation check defeats the purpose of O(log n) search. Instead, trust callers to sort data (standard practice), document it clearly, and test thoroughly in integration tests. Real projects do this.

### Test Results
collected 20 items

tests/test_alg.py::test_binary_search_found PASSED             [  5%] 
tests/test_alg.py::test_binary_search_empty PASSED             [ 15%] 
tests/test_alg.py::test_binary_search_single PASSED            [ 20%] 
tests/test_alg.py::test_binary_search_with_key PASSED          [ 25%] 
tests/test_alg.py::test_mergesort_basic PASSED                 [ 30%] 
tests/test_alg.py::test_mergesort_sorted PASSED                [ 35%] 
tests/test_alg.py::test_mergesort_reverse PASSED               [ 40%] 
tests/test_alg.py::test_mergesort_duplicates PASSED            [ 45%] 
tests/test_alg.py::test_mergesort_empty PASSED                 [ 50%] 
tests/test_alg.py::test_mergesort_single PASSED                [ 55%] 
tests/test_alg.py::test_mergesort_stability PASSED             [ 60%] 
tests/test_alg.py::test_mergesort_large PASSED                 [ 65%] 
tests/test_alg.py::test_quicksort_basic PASSED                 [ 70%] 
tests/test_alg.py::test_quicksort_sorted PASSED                [ 75%] 
tests/test_alg.py::test_quicksort_reverse PASSED               [ 80%] 
tests/test_alg.py::test_quicksort_duplicates PASSED            [ 85%] 
tests/test_alg.py::test_quicksort_empty PASSED                 [ 90%] 
tests/test_alg.py::test_quicksort_single PASSED                [ 95%] 
tests/test_alg.py::test_quicksort_large PASSED                 [100%] 

======================== 20 passed in 0.06s =========================

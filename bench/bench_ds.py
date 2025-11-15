import timeit
from ds.dynamic_array import DynamicArray
from ds.stack import Stack
from ds.queue import RingBufferQueue
from ds.hashset import HashSet

def test_dynamic_array(n):
    arr = DynamicArray()
    for i in range(n):
        arr.append(i)
    for i in range(n):
        arr.pop()

def test_stack(n):
    stack = Stack()
    for i in range(n):
        stack.push(i)
    for i in range(n):
        stack.pop()

def test_queue(n):
    queue = RingBufferQueue()
    for i in range(n):
        queue.enqueue(i)
    for i in range(n):
        queue.dequeue()

def test_hashset(n):
    hs = HashSet()
    for i in range(n):
        hs.add(i)
    for i in range(n):
        hs.contains(i)

if __name__ == "__main__":
    sizes = [1000, 10000, 100000]
    
    print("Dynamic Array:")
    for n in sizes:
        time = timeit.timeit(lambda: test_dynamic_array(n), number=5) / 5
        print(f"  n={n}: {time:.6f} seconds")
    
    print("\nStack:")
    for n in sizes:
        time = timeit.timeit(lambda: test_stack(n), number=5) / 5
        print(f"  n={n}: {time:.6f} seconds")
    
    print("\nQueue:")
    for n in sizes:
        time = timeit.timeit(lambda: test_queue(n), number=5) / 5
        print(f"  n={n}: {time:.6f} seconds")
    
    print("\nHashSet:")
    for n in sizes:
        time = timeit.timeit(lambda: test_hashset(n), number=5) / 5
        print(f"  n={n}: {time:.6f} seconds")
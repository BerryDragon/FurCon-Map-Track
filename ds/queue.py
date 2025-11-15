class RingBufferQueue:
    def __init__(self):
        self.capacity = 8
        self.buffer = [None] * self.capacity
        self.head = 0
        self.tail = 0
        self.size = 0
    
    def enqueue(self, item):
        if self.size == self.capacity:
            self._resize()
        self.buffer[self.tail] = item
        self.tail = (self.tail + 1) % self.capacity
        self.size += 1
    
    def dequeue(self):
        if self.is_empty():
            raise IndexError("Cannot dequeue from empty queue")
        item = self.buffer[self.head]
        self.buffer[self.head] = None
        self.head = (self.head + 1) % self.capacity
        self.size -= 1
        return item
    
    def peek(self):
        if self.is_empty():
            raise IndexError("Cannot peek at empty queue")
        return self.buffer[self.head]
    
    def is_empty(self):
        return self.size == 0
    
    def __len__(self):
        return self.size
    
    def _resize(self):
        new_capacity = self.capacity * 2
        new_buffer = [None] * new_capacity
        for i in range(self.size):
            new_buffer[i] = self.buffer[(self.head + i) % self.capacity]
        self.buffer = new_buffer
        self.head = 0
        self.tail = self.size
        self.capacity = new_capacity
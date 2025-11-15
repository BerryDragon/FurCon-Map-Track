class HashSet:
    def __init__(self):
        self.items = set()
    
    def add(self, item):
        self.items.add(item)
    
    def remove(self, item):
        if item not in self.items:
            raise KeyError(f"{item} not in set")
        self.items.remove(item)
    
    def contains(self, item):
        return item in self.items
    
    def __len__(self):
        return len(self.items)
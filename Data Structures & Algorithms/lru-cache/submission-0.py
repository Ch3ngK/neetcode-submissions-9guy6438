class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.table = {}
        self.queue = deque()

    def get(self, key: int) -> int:
        if key not in self.table:
            return -1
        
        self.queue.remove(key)
        self.queue.append(key)
        val = self.table[key] 

        return val

    def put(self, key: int, value: int) -> None:
        if key in self.table:
            self.queue.remove(key)
        elif (len(self.table) == self.capacity):
            oldestKey = self.queue.popleft()
            del self.table[oldestKey]
        
        self.table[key] = value
        self.queue.append(key)

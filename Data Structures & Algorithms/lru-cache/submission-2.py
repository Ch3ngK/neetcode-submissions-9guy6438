class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.prev = self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.table = {}
        
        # Dummy Nodes for least recently used and most recently used 
        self.left, self.right = Node(0, 0), Node(0, 0) 
        self.left.next = self.right
        self.right.prev = self.left
    
    def remove(self, node):
        leftNode = node.prev
        rightNode = node.next 
        leftNode.next = rightNode
        rightNode.prev = leftNode
    
    def insert(self, node):
        end = self.right.prev
        end.next = node
        self.right.prev = node
        node.next = self.right 
        node.prev = end

    def get(self, key: int) -> int:
        if key not in self.table:
            return -1
        self.remove(self.table[key])
        self.insert(self.table[key])
        return self.table[key].val 

    def put(self, key: int, value: int) -> None:
        if key in self.table:
            self.remove(self.table[key])
        self.table[key] = Node(key, value)
        self.insert(self.table[key]) 
        if (len(self.table) > self.capacity):
            oldest = self.left.next
            self.remove(oldest)
            del self.table[oldest.key]
        

class Node:
    def __init__(self, k, v):
        self.k = k
        self.v = v
        self.prev = None
        self.next = None

class LRUCache:
    def __init__(self, capacity):
        self.cap = capacity
        self.d = {}
        self.left = Node(0,0)
        self.right = Node(0,0)
        self.left.next = self.right
        self.right.prev = self.left

    def remove(self, node):
        p = node.prev
        n = node.next
        p.next = n
        n.prev = p

    def insert(self, node):
        p = self.right.prev
        p.next = node
        node.prev = p
        node.next = self.right
        self.right.prev = node

    def get(self, key):
        if key in self.d:
            node = self.d[key]
            self.remove(node)
            self.insert(node)
            return node.v
        return -1

    def put(self, key, value):
        if key in self.d:
            self.remove(self.d[key])
        node = Node(key, value)
        self.d[key] = node
        self.insert(node)
        if len(self.d) > self.cap:
            lru = self.left.next
            self.remove(lru)
            del self.d[lru.k]

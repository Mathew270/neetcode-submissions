class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None
        self.prev = None
        
class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.store = {}
        self.lru = Node(0, 0)
        self.mru = Node(0, 0)
        
        self.lru.next, self.mru.prev = self.mru, self.lru   # lru <-> mru

    def remove(self, node):
        prev = node.prev
        nextt = node.next

        prev.next = nextt
        nextt.prev = prev

    def insert(self, node):
        prev = self.mru.prev

        # update neighbor ptrs
        prev.next = node
        self.mru.prev = node

        # update node ptrs
        node.next = self.mru
        node.prev = prev

    def get(self, key: int) -> int:
        if key not in self.store:
            return -1

        node = self.store[key]
        # update from list to mru
        self.remove(node)
        self.insert(node)

        value = node.value
        return value
        

    def put(self, key: int, value: int) -> None:
        # if exists
        if key in self.store:
            node = self.store[key]
            node.value = value
            self.remove(node)
            self.insert(node)

        else:
            if len(self.store) == self.capacity:
                node_to_remove = self.lru.next
                self.remove(node_to_remove)
                del self.store[node_to_remove.key]

            node = Node(key, value)
            self.store[key] = node
            self.insert(node)
        

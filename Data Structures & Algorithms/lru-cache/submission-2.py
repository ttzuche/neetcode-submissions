class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}

        # Two dummy nodes
        self.left = Node(0, 0)   # LRU side
        self.right = Node(0, 0)  # MRU side

        self.left.next = self.right
        self.right.prev = self.left
    
    def remove(self, node):
        prev_node = node.prev
        next_node = node.next
        prev_node.next = next_node
        next_node.prev = prev_node
        node.prev = None
        node.next = None

    def insert(self, node):
        # Insert node immediately before self.right
        right_node = self.right
        prev_node = right_node.prev
        # now Connect prev node to the current new node. and new node connect to right.
        right_node.prev = node
        node.next = right_node

        node.prev = prev_node
        prev_node.next = node
        # Update all four necessary connections


    def get(self, key: int) -> int:
        # need to remove the node and insert it again
        # first check if key is inside
        if key not in self.cache:
            return -1

        node = self.cache[key]
        self.remove(node)
        self.insert(node)
        return node.value

    def put(self, key: int, value: int) -> None:
        new_node = Node(key, value)
        if key in self.cache:
            node = self.cache[key]
            self.remove(node)

        self.insert(new_node)
        self.cache[key] = new_node

        if len(self.cache) > self.capacity:
            lru_node = self.left.next
            self.remove(lru_node)
            del self.cache[lru_node.key]


        

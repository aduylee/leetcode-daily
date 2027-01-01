from collections import OrderedDict

# 146. LRU Cache (Medium)
# Time Complexity: O(1) trung bình cho cả get và put
# Space Complexity: O(capacity) - lưu tối đa capacity cặp key-value

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache: OrderedDict[int, int] = OrderedDict()

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)


# --- TEST TRONG VS CODE ---
if __name__ == "__main__":
    lru = LRUCache(2)
    lru.put(1, 1)            # {1: 1}
    lru.put(2, 2)            # {1: 1, 2: 2}
    print(lru.get(1))        # Output: 1
    lru.put(3, 3)            # Evicts 2 -> {1: 1, 3: 3}
    print(lru.get(2))        # Output: -1
    lru.put(4, 4)            # Evicts 1 -> {3: 3, 4: 4}
    print(lru.get(1))        # Output: -1
    print(lru.get(3))        # Output: 3
    print(lru.get(4))        # Output: 4

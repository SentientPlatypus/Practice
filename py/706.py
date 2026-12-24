class MyHashMap:

    def __init__(self):
        self.size = 100007
        self.data = [-1] * self.size

    def _hash(self, k:int):
        return k % self.size

    def put(self, key: int, value: int) -> None:
        pos = self._hash(key)
        self.data[pos] = value

    def get(self, key: int) -> int:
        pos = self._hash(key)
        return self.data[pos]

    def remove(self, key: int) -> None:
        pos = self._hash(key)
        self.data[pos] = -1


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)

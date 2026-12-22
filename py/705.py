class MyHashSet:

    def __init__(self):
        self.size = 100007
        self.data = [''] * self.size
    
    def _hash(self, n:int):
        return n % self.size

    def add(self, key: int) -> None:
        self.data[self._hash(key)] = key

    def remove(self, key: int) -> None:
        self.data[self._hash(key)] = ''
        

    def contains(self, key: int) -> bool:
        return self.data[self._hash(key)] != ''


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)

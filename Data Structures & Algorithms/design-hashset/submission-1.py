class MyHashSet:

    def __init__(self):
        # self.set_arr = []
        self.set_arr = [False] * 1000001
        
    def add(self, key: int) -> None:
        # if key not in self.set_arr:
        #     self.set_arr.append(key)
        self.set_arr[key] = True
        

    def remove(self, key: int) -> None:
        # if key in self.set_arr:
        #     self.set_arr.remove(key)
        self.set_arr[key] = False

    def contains(self, key: int) -> bool:
        # if key in self.set_arr:
        #     return True
        # else:
        #     return False
        return self.set_arr[key]
        
# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)
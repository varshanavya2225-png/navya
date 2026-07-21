import sys
import time
start = time.time()
class Student:
    def __init__(self):
        self.item = []
    def isEmpty(self):
        return self.item == []
    def push(self, id, name, dept):
        self.item.append((id, name, dept))
    def pop(self):
        return self.item.pop()
    def peek(self):
        return self.item[-1]
    def size(self):
        return len(self.item)
    def display(self):
        for i in self.item:
            print(i)
s = Student()
print("Push")
s.push(1, "abc", "cs")
s.push(2, "cd", "ec")
print("Display")
s.display()
print("Pop:", s.pop())
print("Peek:", s.peek())
s.display()
end = time.time()
print("Execution Time:", end - start)
print("Space Used:", sys.getsizeof(s.item), "bytes")

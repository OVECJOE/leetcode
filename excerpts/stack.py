import threading
from typing import Optional, Any

class Node:
    def __init__(self, data: Any, next=None):
        self.data = data
        self.next = next


class Stack:
    def __init__(self):
        self.head: Optional[Node] = None
        self.count: int = 0
        self.lock = threading.Lock()

    @staticmethod
    def new() -> 'Stack':
        return Stack()
    
    def __len__(self) -> int:
        with self.lock:
            return self.count
    
    def __str__(self) -> str:
        curr = self.head
        output = ""

        while curr:
            if curr.next:
                output += f"{curr.data} -> "
            else:
                output += f"{curr.data}\n"
            curr = curr.next
        return output
 
    def peek(self) -> Any:
        with self.lock:
            if not self.head:
                return None
            return self.head.data
    
    def pop(self) -> Any:
        with self.lock:
            if not self.head:
                return None
            
            res = self.head
            self.head = res.next
            self.count -= 1

            return res.data
    
    def push(self, data: Any):
        with self.lock:
            node = Node(data)
            if not self.head:
                self.head = node
            else:
                node.next = self.head
                self.head = node
            self.count += 1


# Usage
stack = Stack.new()
print(len(stack))
stack.push("Daniel")
stack.push("Amarachi")
stack.push("Blessing")
print(len(stack))
print(stack)
stack.pop()
stack.push("Oluchi")
print(stack)
print(stack.peek())
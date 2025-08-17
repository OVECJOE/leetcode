from typing import Optional, Any
import threading

class Node:
    def __init__(self, data: Any, next=None):
        self.data = data
        self.next = next


class Queue:
    def __init__(self):
        self.head: Optional[Node] = None
        self.tail: Optional[Node] = None
        self.count: int = 0
        self.lock = threading.Lock()
    
    @staticmethod
    def new() -> 'Queue':
        return Queue()

    def __len__(self) -> int:
        with self.lock:
            return self.count
    
    def enqueue(self, data: Any):
        with self.lock:
            elem = Node(data)
            if not self.head:
                self.head = elem
                self.tail = elem
            else:
                self.tail.next = elem
                self.tail = elem
            
            self.count += 1
    
    def dequeue(self) -> Any:
        with self.lock:
            if not self.head:
                return None
            
            res = self.head
            self.head = self.head.next

            if not self.head:
                self.tail = None
            
            self.count -= 1
            return res.data

    def peek(self) -> Any:
        with self.lock:
            if not self.head:
                return None
            return self.head.data

    def __str__(self) -> str:
        output = ""

        curr = self.head
        while curr:
            if not curr.next:
                output += f'{curr.data}\n'
            else:
                output += f'{curr.data} <- '
            curr = curr.next
        
        return output


# Usage
queue = Queue.new()
print(len(queue))
queue.enqueue("Daniel")
queue.enqueue("Amarachi")
queue.enqueue("Blessing")
print(len(queue))
print(queue)
queue.dequeue()
queue.enqueue("Oluchi")
print(queue)
print(queue.peek())
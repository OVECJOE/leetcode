from typing import Optional, Any
import threading

class Node:
    def __init__(self, data: Any, next=None):
        self.data = data
        self.next = next


class CircularQueue:
    def __init__(self, size: int):
        self.__head: Optional[Node] = None
        self.__tail: Optional[Node] = None
        self.__size = size
        self.__count = 0
        self.__lock = threading.Lock()

    def is_full(self) -> bool:
        return self.__count == self.__size
    
    def front(self) -> Any:
        with self.__lock:
            if self.is_empty():
                return None
            return self.__head.data
    
    def rear(self) -> Any:
        with self.__lock:
            if self.is_empty():
                return None
            return self.__tail.data
    
    def enqueue(self, data: Any) -> bool:
        with self.__lock:
            if self.is_full():
                return False
            
            new_node = Node(data)
            if not self.__head:
                self.__head = new_node
                self.__tail = new_node
                self.__tail.next = self.__head
            else:
                self.__tail.next = new_node
                self.__tail = new_node
                self.__tail.next = self.__head
            
            self.__count += 1
            return True
    
    def dequeue(self) -> Optional[Any]:
        with self.__lock:
            if not self.__head:
                return None

            res = self.__head
            self.__head = self.__head.next
            if not self.__head:
                self.__tail = None
            else:
                self.__tail.next = self.__head
            
            self.__count += 1
            return res.data
    
    def is_empty(self) -> bool:
        return self.__count == 0
    
    def size(self) -> int:
        return self.__count


queue = CircularQueue(3);
print(queue.enqueue(1)) # return True
print(queue.enqueue(2)) # return True
print(queue.enqueue(3)) # return True
print(queue.enqueue(4)) # return False
print(queue.rear()) # return 3
print(queue.is_full()) # return True
print(queue.dequeue()) # return 1
print(queue.enqueue(4)) # return True
print(queue.rear()) # return 4

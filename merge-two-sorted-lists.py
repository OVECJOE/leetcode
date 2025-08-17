from typing import Optional

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
    
    def __str__(self):
        output = [self.val]
        next_node = self.next
        while next_node:
            output.append(next_node.val)
            next_node = next_node.next
        return str(output)


class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1 and not list2:
            return None

        if not list1:
            return list2
        
        if not list2:
            return list1
        
        if list1.val <= list2.val:
            list1.next = self.mergeTwoLists(list1.next, list2)
            return list1
        else:
            list2.next = self.mergeTwoLists(list1, list2.next)
            return list2


# Example
list1 = ListNode(1, ListNode(4))
list2 = ListNode(2, ListNode(3))

solution = Solution()
print(solution.mergeTwoLists(list1, list2))

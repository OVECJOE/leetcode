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
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return None
        
        if not head.next:
            return head

        head.val, head.next.val = head.next.val, head.val
        head.next.next = self.swapPairs(head.next.next)
        return head


solution = Solution()

print(solution.swapPairs(ListNode(1, ListNode(2, ListNode(
    3, ListNode(4)
)))))

print(solution.swapPairs(None))
print(solution.swapPairs(ListNode(1)))
print(solution.swapPairs(ListNode(1, ListNode(2, ListNode(3)))))

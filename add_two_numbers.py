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
    def _add_with_carry(self, l1: Optional[ListNode], l2: Optional[ListNode], carry: int) -> Optional[ListNode]:
        if not (l1 or l2) and carry == 0:
            return None
        
        operand_1 = l1.val if l1 else 0
        operand_2 = l2.val if l2 else 0

        total_sum = carry + operand_1 + operand_2

        new_val = total_sum % 10
        next_carry = total_sum // 10

        next_node = self._add_with_carry(
            l1.next if l1 else None,
            l2.next if l2 else None,
            next_carry
        )

        return ListNode(new_val, next_node)

    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        return self._add_with_carry(l1, l2, 0)


# Usage
l1 = ListNode(2, ListNode(4, ListNode(3)))
l2 = ListNode(5, ListNode(6, ListNode(4)))

solution = Solution()
print(solution.addTwoNumbers(l1, l2))

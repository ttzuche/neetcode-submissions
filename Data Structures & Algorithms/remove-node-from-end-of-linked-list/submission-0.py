# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # [2,4,6,8,10] n = 2.

        length = 0
        curr = head
        while curr:
            length += 1
            curr = curr.next

        remove_index = length - n

        if remove_index == 0: # Removing head
            return head.next

        pointer = head

         # Stop at the node before the target
        for _ in range(remove_index - 1):
            pointer = pointer.next

        pointer.next = pointer.next.next

        return head

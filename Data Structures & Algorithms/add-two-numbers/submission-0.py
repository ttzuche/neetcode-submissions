# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        if not l1 and not l2:
            return None
        if not l1:
            return l2
        if not l2:
            return l1
        
        # May have different lengths
        # but is ok we can still work it out using pointer traversal

        p1 = l1
        p2 = l2
        # Need to take note of carry
        carry = 0
        dummy = ListNode()
        tail = dummy
        while p1 or p2 or carry:
            p1_val = p1.val if p1 else 0
            p2_val = p2.val if p2 else 0
            summation = p1_val + p2_val + carry
            carry = summation // 10
            digit = summation % 10

            tail.next = ListNode(digit)
            tail = tail.next
            if p1:
                p1 = p1.next

            if p2:
                p2 = p2.next

        return dummy.next
        #     if summation > 9:
        #         carry = 1
        #         tail.next = ListNode(summation - 10)
        #         p1 = p1.next
        #         p2 = p2.next
        #     else:
        #         carry = 0
        #         tail.next = ListNode(summation)
        #         p1 = p1.next
        #         p2 = p2.next
            
        #     tail = tail.next
        # return tail





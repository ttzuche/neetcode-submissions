# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # find the mid
        #      split into half
        # reverse second half
        # then zip

        if not head:
            return None

        slow = head
        fast = head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # Ok now slow is at the half.
        second = slow.next
        slow.next = None
        # now reverse from slow
        prev = None
        curr = second

        while curr:
            nextp = curr.next
            curr.next = prev
            prev = curr
            curr = nextp
        
        first = head
        second = prev

        while second:
            # Save original connections
            next1 = first.next
            next2 = second.next

            # Make new connections
            first.next = second
            second.next = next1

            # Advance pointers
            first = next1
            second = next2
        # so now prev is the new head
        # now is time to zip
        # dummy = ListNode()
        # tail = dummy
        # while prev and head:
        #     tail.next = head
        #     tail.next.next = prev
        #     head = head.next
        #     prev = prev.next
        
        # return tail



   
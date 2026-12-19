# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        # we can first count the len of the linkedlist
        count = 0
        curr = head
        while curr:
            count += 1
            curr = curr.next


        no_groups = count // k
        remaining_count = count % k

        dummy = ListNode()
        dummy.next = head

        group_prev = dummy
        curr = head

        for i in range(no_groups):
            group_start = curr
            prev = None

            for j in range(k):
                next_node = curr.next
                curr.next = prev
                prev = curr
                curr = next_node
            
            group_prev.next = prev
            group_start.next = curr

            group_prev = group_start
        return dummy.next

            



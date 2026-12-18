# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
import heapq

class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        if not lists:
            return None
        
        # pointers = lists.copy()

        heap = []
        for i, node in enumerate(lists):
            if node:
                heap.append((node.val, i, node))
                # Here we add the elements into the list, which we have not heapify
        heapq.heapify(heap)

        dummy = ListNode()
        tail = dummy

        while heap:
            min_val, min_index, min_node = heapq.heappop(heap)
            tail.next = min_node
            tail = tail.next

            if min_node.next:
                heapq.heappush(
                    heap, (min_node.next.val, min_index, min_node.next)
                )

        return dummy.next


            


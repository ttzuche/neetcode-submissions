import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # we can first sort them by ascending, the last 2 element is always the heaviest.

        heap = [-stone for stone in stones]
        heapq.heapify(heap)

        # heap is a min heap by default, so smallest is the largest.
        while len(heap) > 1:
            p = -heapq.heappop(heap)
            q = -heapq.heappop(heap)

            diff = p - q
            if diff > 0:
                heapq.heappush(heap, -diff)
        
        return -heap[0] if heap else 0
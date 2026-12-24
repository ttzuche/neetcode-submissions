import math
import heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # we can have a hashmap with key distance, value the list of coor.
        # we will store a min heap. and create it with the distance.
        
        # nvm we will store tuple
        heap = [(math.sqrt(x**2 + y**2),x, y) for x, y in points]
        heapq.heapify(heap)

        result = []
        for i in range(k):
            distance, x, y = heapq.heappop(heap)
            result.append([x, y])
        return result
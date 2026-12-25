class MedianFinder:

    def __init__(self):
        # We have 2 heaps
        # One max heap, one min heap.
        # Max heap stores small elelment while min heap stores large
        self.small = []
        self.big = []
        self.length = 0
        
        # small should be >= big by at most 1.
        # if length is odd then return max of small.
        # else if length is even then return avg of max of small and min of big.

    def addNum(self, num: int) -> None:

         # Insert into the appropriate heap
        if not self.small or num <= -self.small[0]:
            heapq.heappush(self.small, -num)
        else:
            heapq.heappush(self.big, num)

        # Rebalance the heaps
        if len(self.small) > len(self.big) + 1:
            curr = -heapq.heappop(self.small)
            heapq.heappush(self.big, curr)

        elif len(self.big) > len(self.small):
            curr = heapq.heappop(self.big)
            heapq.heappush(self.small, -curr)

        # case 1:
        # length is even (means small and big same size)
        # if nums is <= small, we will pop the curr small, put it to big, then add our num to small.
        # if nums is > small, we will pop the curr big, put it in small, then add our num to big.
        # if self.length % 2 == 0:
        #     if num <= -self.small[0]:
        #         curr = -heapq.heappop(self.small)
        #         heapq.heappush(self.big, curr)
        #         heapq.heappush(self.small, -num)
        #     else:
        #         curr = heapq.heappop(self.big)
        #         heapq.heappush(self.small, -curr)
        #         heapq.heappush(self.big, num)

        # else:
        #     curr = -heapq.heappop(self.small)
        #     if num <= -self.small[0]:
        #         heapq.heappush(self.big, curr)
        #         heapq.heappush(self.small, -num)
        #     else:
        #         heapq.heappush(self.big, num)
        
        # self.length += 1
        # # if length is odd (means small has 1 element more),
        # # we will pop the curr small, then compare
        # # if nums is <= small,
        # # add curr into big, and then num into small.
        # # if nums is > small, just add to big.

    def findMedian(self) -> float:
        # if self.length % 2 == 0:
        #     return (-self.small[0] + self.big[0]) / 2
        # else:
        #     return -self.small[0]
        if len(self.small) == len(self.big):
            return (-self.small[0] + self.big[0]) / 2

        return -self.small[0]

        
        
from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        result = []
        q = deque()

        for right in range(len(nums)):
            left = right - k + 1

            # 1. Remove expired indices from the front
            if q and q[0] < left:
                q.popleft()

            # 2. Remove smaller candidates from the back
            incoming = nums[right]
            while q and nums[q[-1]] <= incoming:
                q.pop()

            # 3. Append the incoming index
            q.append(right)

            # 4. If window is complete, append maximum
            if left >= 0:
                result.append(nums[q[0]])

        return result

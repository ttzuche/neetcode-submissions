class Solution:
    def trap(self, height: list[int]) -> int:
        # DP problem. the first and last block will always have no water on it as the sides are opened

        # DP[i] represents the max height to its right.
        # A rain can only be collected if the bar at i is <= the right.
        # [0,1,0,2,1,0,1,3,2,1,2,1]
        # [0,1,2,3]        
        # DP[0] = 1
        # DP[1] = 2


        n = len(height)
        left_max = [0] * n
        right_max = [0] * n
        water = [0] * n
        left_max[0] = height[0]
        right_max[n - 1] = height[n - 1]

        for i in range(1, n):
            left_max[i] = max(left_max[i - 1], height[i])

        for i in range(n - 2, -1, -1):
            right_max[i] = max(right_max[i + 1], height[i])

        for i in range(n):
            water[i] = min(left_max[i], right_max[i]) - height[i]
        
        return sum(water)
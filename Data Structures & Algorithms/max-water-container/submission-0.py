class Solution:
    def maxArea(self, height: list[int]) -> int:
        # To find area take the minimum height of the 2 taller one and multiply by j - i
        i = 0
        j = len(height) - 1
    
        max_area = 0
        while i < j:
            area = min(height[i], height[j]) * (j - i)
            if area > max_area:
                max_area = area
                
            if height[i] < height[j]:
                i += 1
            else:
                j -= 1

        return max_area

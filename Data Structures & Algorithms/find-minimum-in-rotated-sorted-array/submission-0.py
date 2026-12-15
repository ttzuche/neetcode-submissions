class Solution:
    def findMin(self, nums: List[int]) -> int:
        n = len(nums)
        left = 0
        right = n - 1
        lowest = float('inf')

        while left < right:
            mid = left + (right - left) // 2
            val = nums[mid]
            if val > nums[right]:
                left = mid + 1
            else:
                right = mid

        return nums[left]

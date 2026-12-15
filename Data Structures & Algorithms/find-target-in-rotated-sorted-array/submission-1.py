class Solution:
    def search(self, nums: List[int], target: int) -> int:
        4,5,6,7,0,1,2
        left = 0
        right = len(nums) - 1
        while left <= right:
            middle = left + (right - left) // 2
            val = nums[middle]

            if val == target:
                return middle
            
            if nums[left] <= val: # Left half sorted
                if nums[left] <= target < val:
                    right = middle - 1
                else:
                    left = middle + 1
            
            else: # Right half sorted
                if nums[right] >= target > val:
                    left = middle + 1
                else:
                    right = middle - 1

        return -1


            
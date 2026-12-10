class Solution:
    # a + b + c = 0
    # b + c = -a
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        # [-4,-1,-1,0,1,2]
        # a here is 4
        n = len(nums)
        result = []
        for i in range(n - 2):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            a = nums[i]
            target = -a
            left = i + 1
            right = n - 1

            while left < right:
                total = nums[left] + nums[right]

                if total < target:
                    left += 1
                elif total > target:
                    right -= 1
                else:
                    
                    result.append([a, nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1

        return result



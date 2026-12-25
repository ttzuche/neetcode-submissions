class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:

        result = []
        subset = []

        def dfs(index):
            if index == len(nums):
                result.append(subset.copy())
                return
            
            # include
            subset.append(nums[index])
            dfs(index + 1)

            # Undo inclusion
            subset.pop()

            dfs(index + 1)

        dfs(0)
        return result

        
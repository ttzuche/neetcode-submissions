class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []

        def dfs(start, combi, remaining):
            if remaining < 0:
                return

            if remaining == 0:
                result.append(combi)
                return

            for i in range(start, len(nums)):
                # Fill in the recursive call
                dfs(i, combi + [nums[i]], remaining - nums[i])

        dfs(0, [], target)
        return result
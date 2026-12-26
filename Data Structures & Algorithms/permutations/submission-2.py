class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []
        path = []
        n = len(nums)
        used = set()

        def backtrack():
            if len(path) == n:
                result.append(path.copy())
                return

            for num in nums:
                if num in used:
                    continue
                
                path.append(num)
                used.add(num)

                backtrack()

                path.pop()
                used.remove(num)

        backtrack()
        return result
            
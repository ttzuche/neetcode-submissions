class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        
        # I think we should start from the back.
        # Use a stack?

        stack = []
        n = len(temperatures)
        result = [0] * n

        for i in range(n - 1, -1, -1):
            temp = temperatures[i]

            # 1. Remove candidates that are not warmer
            while stack and temp >= temperatures[stack[-1]]:
                stack.pop()

            # 2. If a warmer candidate remains
            if stack:
                result[i] = stack[-1] - i

            # 3. Store current index
            stack.append(i)

        return result

 



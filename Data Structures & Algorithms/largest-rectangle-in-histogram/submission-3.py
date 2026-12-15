class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        largest = 0
        stack = []
        n = len(heights)

        for i in range(n):
            height = heights[i]
            start = i

            # Shorter bar blocks previous rectangles
            while stack and stack[-1][1] > height:
                index, h = stack.pop()

                # Calculate the completed rectangle
                width = i - index
                area = width * h
                largest = max(largest, area)

                # Current rectangle can extend backwards
                start = index

            stack.append((start, height))

        # Remaining rectangles extend to the end
        for index, height in stack:
            area = height * (n - index)
            largest = max(largest, area)


        return largest
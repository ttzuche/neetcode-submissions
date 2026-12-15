class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # we can treat this as one whole array. we can convert this into a list
        # then do normal binary sort.

        rows = len(matrix)
        cols = len(matrix[0])
        array = []
        for r in range(rows):
            for c in range(cols):
                array.append(matrix[r][c])
        
        left = 0
        right = len(array) - 1
        while left <= right:
            mid = left + (right - left) // 2
            val = array[mid]
            if val == target:
                return True
            elif val > target:
                right = mid - 1
            else:
                left = mid + 1
        
        return False

    
        
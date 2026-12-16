class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        m = len(nums1)
        n = len(nums2)

        half = (m + n + 1) // 2

        left = 0
        right = m
        while left <= right:
            i = (left + right) // 2
            # i is the number of elements in m that is partition?
            j = half - i
            a_left = nums1[i - 1] if i > 0 else float("-inf")
            a_right = nums1[i] if i < m else float("inf")

            b_left = nums2[j - 1] if j > 0 else float("-inf")
            b_right = nums2[j] if j < n else float("inf")

            if a_left > b_right:
                # Too many taken from A
                right = i - 1
            elif b_left > a_right:
                # Too few taken from A
                left = i + 1
            else:
                max_left = max(a_left, b_left)
                min_right = min(a_right, b_right)

                if (m + n) % 2 == 1:
                    return max_left

                return (max_left + min_right) / 2


 
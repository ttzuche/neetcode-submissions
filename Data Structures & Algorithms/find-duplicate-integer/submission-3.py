class Solution:
    def findDuplicate(self, nums: List[int]) -> int:

        slow = 0
        fast = 0

        while True:
            # Move slow one step
            slow = nums[slow]

            # Move fast two steps
            fast = nums[nums[fast]]

            # Break when both pointers meet
            if slow == fast:
                break

        slow = 0

        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]

        return slow

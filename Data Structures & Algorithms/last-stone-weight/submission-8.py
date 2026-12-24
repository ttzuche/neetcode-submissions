class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # we can first sort them by ascending, the last 2 element is always the heaviest.

        sorted_stones = sorted(stones)
        while len(sorted_stones) > 1:
            heavy1 = sorted_stones.pop()
            heavy2 = sorted_stones.pop()

            difference = heavy1 - heavy2

            if difference > 0:
                sorted_stones.append(difference)
                sorted_stones.sort()

        return sorted_stones[0] if sorted_stones else 0
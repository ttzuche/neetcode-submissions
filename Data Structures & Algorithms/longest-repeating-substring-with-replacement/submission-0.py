class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        n = len(s)
        longest = 0
        counts = defaultdict(int)

        for right in range(n):
            counts[s[right]] += 1
            window_length = right - left + 1
            highest_frequency = max(counts.values())
            
            while right - left + 1 - max(counts.values()) > k:
                counts[s[left]] -= 1
                left += 1
            
            longest = max(longest, right - left + 1)
        return longest


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        longest = 0
        n = len(s)
        seen = set()
        for r in range(n):
            while s[r] in seen:
                seen.remove(s[left])
                left += 1
            
            seen.add(s[r])

            longest = max(longest, r - left + 1)
        return longest

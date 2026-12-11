class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        m = len(s1)
        n = len(s2)
        
        if m > n:
            return False
            
        target = [0] * 26
        count = [0] * 26
        for i in range(m):
            target[ord(s1[i]) - ord('a')] += 1
            count[ord(s2[i]) - ord('a')] += 1

        if target == count:
            return True
        
        for right in range(m, n):
            incoming_letter = s2[right]
            outgoing_letter = s2[right - m]

            count[ord(incoming_letter) - ord('a')] += 1
            count[ord(outgoing_letter) - ord('a')] -= 1
            if target == count:
                return True
        return False
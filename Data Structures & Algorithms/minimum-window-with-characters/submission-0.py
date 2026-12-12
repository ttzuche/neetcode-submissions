class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "": return ""
        countT, window = {}, {}
        
        for c in t:
            countT[c] = 1 + countT.get(c,0)
        
        # need is the unique number of elem.
    
        have, need = 0, len(countT)
        result, resultL = [-1, -1], float('inf')
        l = 0
        for r in range(len(s)):
            c = s[r]
            window[c] = 1 + window.get(c, 0)
            if c in countT and countT[c] == window[c]:
                have += 1
            
            while have == need: # Satisfies
                if r - l + 1 < resultL:
                    result = [l, r]
                    resultL = r - l + 1
                
                window[s[l]] -= 1
                if s[l] in countT and countT[s[l]] > window[s[l]]:
                    have -= 1
                
                l += 1
        
        l, r = result
        return s[l:r+1] if resultL != float('inf') else ""
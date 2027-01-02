class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""

        need = {}
        for ch in t:
            need[ch] = need.get(ch, 0) + 1
        
        window = {s[0] : 1}
        left = right = winLen = bestStart = 0
        bestLen = float("inf")

        while left < len(s) and right < len(s):
            valid = True
            for ch in need:
                if window.get(ch, 0) < need[ch]:
                    valid = False
                    break
            
            if valid:
                winLen = right - left + 1
                if winLen < bestLen:
                    bestLen = winLen
                    bestStart = left

                window[s[left]] -= 1
                left += 1

            else:
                right += 1
                if right < len(s):
                    window[s[right]] = window.get(s[right], 0) + 1
        
        if bestLen == float("inf"):
            return ""
            
        return s[bestStart: bestStart + bestLen]
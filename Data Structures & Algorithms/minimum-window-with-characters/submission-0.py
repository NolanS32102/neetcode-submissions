class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""

        t_freq = {}
        for ch in t:
            t_freq[ch] = t_freq.get(ch, 0) + 1
        
        window = {s[0]: 1}
        left = right = winLen = bestStart = 0
        bestLen = float("inf")
        while left < len(s) and right < len(s):
            validWin = True
            for ch in t_freq:
                if window.get(ch, 0) < t_freq[ch]:
                    validWin = False
                    break

            if validWin:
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
        
        return s[bestStart : bestStart + bestLen]


class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        if not s:
            return 0

        left = right = 0
        maxWinLen = 1
        charFreq = {s[0]: 1}

        while left < len(s) and right < len(s):
            winLen = right - left + 1
            mostFreq = max(charFreq.values())

            val = winLen - mostFreq
            if val > k:
                charFreq[s[left]] -= 1  # Remove outgoing character
                left += 1
            else:
                maxWinLen = max(maxWinLen, winLen)
                right += 1

                if right < len(s):
                    # Add incoming character
                    charFreq[s[right]] = charFreq.get(s[right], 0) + 1

        return maxWinLen
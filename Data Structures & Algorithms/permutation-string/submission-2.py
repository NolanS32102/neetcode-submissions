class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        s1_freq = dict.fromkeys("abcdefghijklmnopqrstuvwxyz", 0)
        s2_freq = dict.fromkeys("abcdefghijklmnopqrstuvwxyz", 0)

        for i in range(len(s1)):
            s1_freq[s1[i]] += 1
            s2_freq[s2[i]] += 1

        left = 0
        right = len(s1) - 1

        while right < len(s2):
            if s1_freq == s2_freq:
                return True

            s2_freq[s2[left]] -= 1
            left += 1
            right += 1

            if right < len(s2):
                s2_freq[s2[right]] += 1

        return False


        
        


class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        s1_freq = dict.fromkeys("abcdefghijklmnopqrstuvwxyz", 0)
        for i in range(len(s1)):
            s1_freq[s1[i]] = s1_freq.get(s1[i], 0) + 1

        s2_freq = dict.fromkeys("abcdefghijklmnopqrstuvwxyz", 0)
        left = 0
        right = len(s1) - 1

        while right < len(s2):
            for i in range(left, right + 1):
                 s2_freq[s2[i]] = s2_freq.get(s2[i], 0) + 1
            
            if s1_freq == s2_freq:
                return True
            
            for char in s2_freq:
                s2_freq[char] = 0
            
            right += 1
            left += 1

        return False


        
        


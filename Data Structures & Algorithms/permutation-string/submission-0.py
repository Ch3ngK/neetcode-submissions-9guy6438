class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_arr = [0] * 26
        s2_arr = [0] * 26
        for i in range(len(s1)):
            letter = s1[i]
            index = ord(letter) - ord('a')
            s1_arr[index] += 1
        for j in range(len(s2) - len(s1) + 1):
            s2_arr = [0] * 26
            for k in range(j, j + len(s1)):
                letter = s2[k]
                index = ord(letter) - ord('a')
                s2_arr[index] += 1
            if (s1_arr == s2_arr):
                return True
    
        return False
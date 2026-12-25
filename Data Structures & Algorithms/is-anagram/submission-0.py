class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        letters = {}
        for l in s:
            if l not in letters:
                letters[l] = 1
            else:
                letters[l] += 1
        
        for l in t:
            if l not in letters:
                return False
            else:
                letters[l] -= 1
        
        res = True
        for l in letters:
            if letters[l] != 0:
                res = False
        return res

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # if sorted(s) == sorted(t):
        #     return True
        # return False
        if len(s) != len(t):
            return False
        count = {}
        for i in range(len(s)):
            count[s[i]] = count.get(s[i], 0) + 1
        for i in range(len(t)):
            count[t[i]] = count.get(t[i], 0) - 1
        
        
        return all(value==0 for value in count.values())
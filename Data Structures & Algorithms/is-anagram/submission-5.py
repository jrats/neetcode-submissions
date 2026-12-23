class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return Counter(s) == Counter(t)
        # if len(s) != len(t):
        #     return False
        # if sorted(s) == sorted(t):
        #     return True
        # return False

        # h_map = {}
        # for i in range(len(s)):
        #     h_map[s[i]] = h_map.get(s[i],0) + 1
        # for j in range(len(t)):
        #     h_map[t[j]] = h_map.get(t[j],0) - 1
        
        # return all(value==0 for value in h_map.values())

        # count = [0] * 26

        # for i in range(len(s)):
        #     count[ord(s[i]) - ord('a')] += 1
        #     count[ord(t[i]) - ord('a')] -= 1

        # for val in count:
        #     if val !=0:
        #         return False
        # return True



        


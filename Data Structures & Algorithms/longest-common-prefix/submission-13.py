class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        # iterate through the first string and pick chars and iterate through                the rest to see if they have the same chars 
        
            # b a t 
            # b a g
            # b a n k
            # b a n d



            # d a n c e
            # d a g
            # d a n g e r
            # d a m a g e

            # n e e t
            # f e e t
        # result = ""
        # s = strs[0]

        # for i in range(len(s)):
        #     # char = s[i]
        #     for j in range(1, len(strs)):
        #         if i >= len(strs[j]) or s[i] != strs[j][i]:
        #             return s[:i]
        #     # result += char

        # return s

        # horizontal scaling

        # s = strs[0]
        # prefix_len = len(s)

        # for word in strs:
        #     i = 0 
        #     while i < min(prefix_len, len(word)):
        #         if s[i] != word[i]:
        #             break
        #         i += 1
                
        #     prefix_len = i

        #     if prefix_len == 0:
        #         return ""
        # return s[:i]

        # sorting 

        strs.sort()

        first = strs[0]
        last = strs[-1]

        i = 0
        while i < min(len(first), len(last)):
            if first[i] != last[i]:
                break
            i+=1
        return first[:i]
            

            
            

                

            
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
        result = ""
        s = strs[0]

        for i in range(len(s)):
            char = s[i]
            for j in range(1, len(strs)):
                if i >= len(strs[j]) or char != strs[j][i]:
                    return result
            result += char
        return result
            
            

                

            
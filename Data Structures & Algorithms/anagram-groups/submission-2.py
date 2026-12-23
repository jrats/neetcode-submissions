class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # result = []
        # visited = set()
        # for i in range(len(strs)):
        #     if strs[i] in visited:
        #         continue
        #     l = [strs[i]]
        #     visited.add(strs[i])

        #     for j in range(i+1, len(strs)):
        #         if sorted(strs[i]) == sorted(strs[j]):
        #             l.append(strs[j])
        #             visited.add(strs[j])
        #     result.append(l)
        # return result 
        


        result = defaultdict(list)

        for word in strs:
            key = ''.join(sorted(word))
            result[key].append(word)

        return list(result.values())


                
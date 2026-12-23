class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        #build graph with indegree of characters
        graph = defaultdict(set)

        indegree= {c: 0 for word in words for c in word}

        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i+1]

            min_len = min(len(w1), len(w2))

            found = False

            for j in range(min_len):
                if w1[j] != w2[j]:

                    if w2[j] not in graph[w1[j]]: 
                        graph[w1[j]].add(w2[j])
                        indegree[w2[j]] += 1

                    found = True
                    break
            if not found and len(w1) > len(w2):
                return ""


        # kahn's graph to determine final ordering 

        queue = deque(char for char in indegree if indegree[char]==0)

        order = []

        while queue:
            char = queue.popleft()
            order.append(char)

            for nei in graph[char]:
                indegree[nei] -= 1

                if indegree[nei] == 0:
                    queue.append(nei)

        if len(order) != len(indegree):
            return ""
        return "".join(order)
            
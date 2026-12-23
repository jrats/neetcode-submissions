class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0
        patternMap = defaultdict(list)
        for word in wordList:
            for i in range(len(word)):
                pattern = word[:i] + "*" + word[i+1:]
                patternMap[pattern].append(word)

        queue = deque([(beginWord, 1)])
        visited = {beginWord}


        while queue:
            word, step = queue.popleft()
            
            if word == endWord:
                return step

            for i in range(len(word)):
                pattern = word[:i] + "*" + word[i+1:]
                for neighbor in patternMap[pattern]:
                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append((neighbor, step+1))

                patternMap[pattern] = []
        return 0





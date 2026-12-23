class TrieNode:
    def __init__(self):
        self.children = {}
        self.endOfString = False

class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        current = self.root

        for ch in word:
            if ch not in current.children:
                current.children[ch] = TrieNode()
            current = current.children[ch]
        current.endOfString = True

    def search(self, word: str) -> bool:

        def dfs(node, index):
            if index == len(word):
                return node.endOfString
            ch = word[index]
            if ch == ".":
                for child in node.children.values():
                    if dfs(child, index+1):
                        return True
                return False

            if ch not in node.children:
                return False
            
            return dfs(node.children[ch],index+1)
        
        return dfs(self.root, 0)

        

class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        if not board or not board[0]:
            return []

        root = TrieNode()
        for word in words:
            current = root
            for ch in word:
                if ch not in current.children:
                    current.children[ch] = TrieNode()
                current = current.children[ch]
            current.word = word
        
        rows = len(board)
        cols = len(board[0])
        result = []

        def dfs(r, c, node):
            ch = board[r][c]

            if ch not in node.children:
                return
            
            current = node.children[ch]

            if current.word:
                result.append(current.word)
                current.word = None

            board[r][c] = "#"

            for dx, dy in [(1,0), (-1,0), (0,1), (0, -1)]:
                rr = r + dx
                cc = c + dy

                if 0 <= rr < rows and 0 <= cc < cols:
                    if board[rr][cc] != "#":
                        if board[rr][cc] in current.children:
                            dfs(rr, cc, current)

            board[r][c] = ch


        for r in range(rows):
            for c in range(cols):

                if board[r][c] in root.children:
                    dfs(r, c, root)

        return result


        



        

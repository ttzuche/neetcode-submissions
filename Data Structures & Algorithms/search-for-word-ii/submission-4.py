class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        result = []
        root = TrieNode()
        visited = set()

        for word in words:
            curr = root
            for letter in word:
                if letter not in curr.children:
                    curr.children[letter] = TrieNode()
                
                curr = curr.children[letter]
            curr.word = word

        rows = len(board)
        cols = len(board[0])

        def dfs(r, c, node):
            if not (0 <= r < rows and 0 <= c < cols):
                return

            if (r, c) in visited:
                return

            letter = board[r][c]
            if letter not in node.children:
                return
            
            node = node.children[letter]
            if node.word is not None:
                result.append(node.word)
                node.word = None

            visited.add((r,c))
            dfs(r + 1, c, node)
            dfs(r - 1, c, node)
            dfs(r, c + 1, node)
            dfs(r, c - 1, node)

            visited.remove((r, c))
        for r in range(rows):
            for c in range(cols):
                dfs(r, c, root)
        return result


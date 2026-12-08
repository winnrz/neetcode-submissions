class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_EoW = False

    def addWord(self, word):
        curr = self

        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.is_EoW = True

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()

        for word in words:
            root.addWord(word)

        rows, columns = len(board), len(board[0])

        seen, res = set(), set()

        def backtrack(r, c, node, word):
            if (
                r < 0
                or c < 0
                or r == rows
                or c == columns
                or (r, c) in seen
                or board[r][c] not in node.children
            ):
                return

            seen.add((r, c))

            node = node.children[board[r][c]]
            word += board[r][c]
            if node.is_EoW:
                res.add(word)

            backtrack(r + 1, c, node, word)
            backtrack(r - 1, c, node, word)
            backtrack(r, c + 1, node, word)
            backtrack(r, c - 1, node, word)

            seen.remove((r, c))

        for r in range(rows):
            for c in range(columns):
                backtrack(r, c, root, "")

        return list(res)

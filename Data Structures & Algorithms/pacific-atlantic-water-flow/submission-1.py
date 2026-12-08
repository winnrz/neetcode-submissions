class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows, cols = len(heights), len(heights[0])
        res = []

        def dfs(r, c, prev, visit):
            nonlocal pacific, atlantic
            # Stepped off the grid = reached an ocean
            if r < 0 or c < 0:
                pacific = True
                return
            if r >= rows or c >= cols:
                atlantic = True
                return
            # Can't flow uphill, and don't revisit
            if (r, c) in visit or heights[r][c] > prev:
                return

            visit.add((r, c))
            for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                dfs(r + dr, c + dc, heights[r][c], visit)

        for r in range(rows):
            for c in range(cols):
                pacific = atlantic = False
                dfs(r, c, heights[r][c], set())
                if pacific and atlantic:
                    res.append([r, c])

        return res
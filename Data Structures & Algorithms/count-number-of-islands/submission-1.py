class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows, columns = len(grid), len(grid[0])
        visited = set()
        island_count = 0

        def dfs(
            r,
            c,
        ):
            if (
                r < 0
                or c < 0
                or r >= rows
                or c >= columns
                or grid[r][c] == "0"
                or (r, c) in visited
            ):
                return

            visited.add((r, c))
            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)

        for r in range(rows):
            for c in range(columns):
                if grid[r][c] == "1" and (r, c) not in visited:
                    # Perform a DFS to find neighboring ones
                    dfs(r, c)
                    island_count += 1

        return island_count

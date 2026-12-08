class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj_list = {i: [] for i in range(n)}
        for i, j in edges:
            adj_list[i].append(j)
            adj_list[j].append(i)

        visited = set()

        def dfs(curr):
            if curr in visited:
                return
            visited.add(curr)
            for neighbor in adj_list[curr]:
                dfs(neighbor)

        res = 0
        for node in range(n):
            if node not in visited:
                res += 1
                dfs(node)
        return res
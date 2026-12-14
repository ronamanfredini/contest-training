class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        visited = set()
        def dfs(i, j):
            INF = 2147483647
            key = (i, j)
            if i < 0 or j < 0 or i >= len(grid) or j >= len(grid[i]) or key in visited:
                return INF
            
            if grid[i][j] == -1:
                return INF - 1

            if grid[i][j] == 0:
                return 0
            
            visited.add(key)
            
            res = min(dfs(i + 1, j), dfs(i - 1, j), dfs(i, j + 1), dfs(i, j - 1)) + 1
            return res

        for i in range(len(grid)):
            for j in range(len(grid[i])):
                grid[i][j] = dfs(i, j)

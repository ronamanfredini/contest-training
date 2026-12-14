from typing import List

class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        islands = {}
        max_i = 0

        def dfs(i, j):
            key = (i, j)
            if i < 0 or j < 0 or i >= len(grid) or j >= len(grid[i]) or islands.get(key, False) or grid[i][j] == 0:
                return 0
            
            islands[key] = True
            return 1 + dfs(i + 1, j) + dfs(i - 1, j) + dfs(i, j + 1) + dfs(i, j - 1)

        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == 1:
                    max_i = max(max_i, dfs(i, j))
                
        return max_i
        
    

def print_grid(grid: List[List[int]]) -> None:
    """Print grid with row/col indices: '#' for land, '.' for water."""
    print("    " + " ".join(str(j % 10) for j in range(len(grid[0]))))
    for i, row in enumerate(grid):
        print(f"{i:>2}  " + " ".join("#" if c else "." for c in row))


def run_case(grid: List[List[int]]) -> None:
    """Run maxAreaOfIsland on grid and print the result."""
    print(f"grid={grid}")
    print_grid(grid)
    result = Solution().maxAreaOfIsland([row[:] for row in grid])
    print(f"  got={result}")


run_case([[0,0,1,0,0,0,0,1,0,0,0,0,0],[0,0,0,0,0,0,0,1,1,1,0,0,0],[0,1,1,0,1,0,0,0,0,0,0,0,0],[0,1,0,0,1,1,0,0,1,0,1,0,0],[0,1,0,0,1,1,0,0,1,1,1,0,0],[0,0,0,0,0,0,0,0,0,0,1,0,0],[0,0,0,0,0,0,0,1,1,1,0,0,0],[0,0,0,0,0,0,0,1,1,0,0,0,0]])

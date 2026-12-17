from typing import List
from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        fresh_oranges = 0
        time = 0
        q = deque()
        q_block = []
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == 1:
                    fresh_oranges += 1
                if grid[i][j] == 2:
                    q_block.append((i, j))
        q.append(q_block)
        

        while len(q) > 0:
            block = q.popleft()
            n_block = []
            time += 1
            while len(block) > 0:
                i, j = block.pop()
                if i + 1 < len(grid) and grid[i + 1][j] == 1:
                    grid[i + 1][j] = 2
                    n_block.append((i + 1, j))
                    fresh_oranges -= 1
                if i - 1 >= 0 and grid[i - 1][j] == 1:
                    grid[i - 1][j] = 2
                    fresh_oranges -= 1
                    n_block.append((i - 1, j))
                if j + 1 < len(grid) and grid[i][j + 1] == 1:
                    grid[i][j + 1] = 2
                    fresh_oranges -= 1
                    n_block.append((i, j + 1))
                if j - 1 >= 0 and grid[i][j - 1] == 1:
                    grid[i][j - 1] = 2
                    fresh_oranges -= 1
                    n_block.append((i, j - 1))
            print(grid)

            if len(n_block) > 0:
                q.append(n_block)

        return time if fresh_oranges == 0 else -1


def run_case(grid: List[List[int]]) -> None:
    """Run orangesRotting on a copy of grid and print the result."""
    print(f"grid={grid}")
    result = Solution().orangesRotting([row[:] for row in grid])
    print(f"  got={result}")


run_case([[1, 1, 0], 
          [0, 1, 1], 
          [0, 1, 2]])

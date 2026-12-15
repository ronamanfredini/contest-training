from typing import List, Optional

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        memo = {}
        def dfs(i, j, visited = set()):
            INF = 2147483647
            key = (i, j)
            if i < 0 or j < 0 or i >= len(grid) or j >= len(grid[i]) or key in visited:
                return INF

            if grid[i][j] == 0:
                return 0
            if grid[i][j] == -1:
                return INF

            visited.add(key)

            if key in memo:
                return memo.get(key)


            
            res = min(dfs(i + 1, j, visited), dfs(i - 1, j, visited), dfs(i, j + 1, visited), dfs(i, j - 1, visited)) + 1
            memo[key] = res
            return res

        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] != -1:
                    res = grid[i][j] = dfs(i, j)
                    grid[i][j]= res


def print_grid(label: str, grid: List[List[int]]) -> None:
    """Print grid as right-aligned rows; 2147483647 shows as INF, other values raw."""
    cells = [["INF" if v == 2147483647 else str(v) for v in row] for row in grid]
    width = max((len(c) for row in cells for c in row), default=0)
    print(f"{label}:")
    for row in cells:
        print("    " + " ".join(c.rjust(width) for c in row))


def run_case(grid: List[List[int]], expected: Optional[List[List[int]]] = None) -> None:
    """Run islandsAndTreasure on a copy of grid; print result and PASS/FAIL if expected given."""
    print_grid("grid", grid)
    got = [row[:] for row in grid]
    Solution().islandsAndTreasure(got)
    print_grid("  got", got)
    if expected is None:
        return
    print_grid("  expected", expected)
    print("  -> " + ("PASS" if got == expected else "FAIL"))


# run_case([
#     [2147483647, -1, 0, 2147483647],
#     [2147483647, 2147483647, 2147483647, -1],
#     [2147483647, -1, 2147483647, -1],
#     [0, -1, 2147483647, 2147483647],
# ])

INF = 2147483647
# run_case(
#     [
#         [0, INF, -1],
#         [INF, -1, INF],
#         [INF, INF, INF],
#     ],
#     [
#         [0, 1, -1],
#         [1, -1, 5],
#         [2, 3, 4],
#     ],
# )

run_case(
    [
        [0, INF],
        [INF, INF],
    ],
    [
        [0, 1],
        [1, 2],
    ],
)

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        res = 0 
        rows = len(grid)
        cols = len(grid[0])
        def backtracking(r, c, visited):
            if r < 0 or c < 0 or c >= cols or r >= rows or  grid[r][c] == '0' or (r, c) in visited:
                return 

            visited.add((r, c))
            backtracking(r + 1, c, visited)
            backtracking(r - 1, c, visited)
            backtracking(r, c + 1, visited)
            backtracking(r, c - 1, visited)

            return 1 

        k = set()
        for r in range(rows):
            for c in range(cols):
                if backtracking(r, c, k):
                    res += 1 

        return res


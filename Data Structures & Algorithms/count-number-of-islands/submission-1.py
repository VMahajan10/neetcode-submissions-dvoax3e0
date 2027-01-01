class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # '1' represents land and '0' represents water 

        # We want to find the number fo islands 

        #Neighboring group of 1's

        #Define a full structure of an island we basically need to track all of the neightbors and we would need to find the longest singular area of connected 1's before we reach end of island where all of the other neighbor's are just 0's. 

        #We also need to track the land pieces visited and we can basically by using a visited array 

        #Search neighbors in an array. We can use BFS(breadth first search)

        #We use a backtracking. in the we apply direction (left, right, down, up) to traverse adjancent directions of a node after we mark it visited and we continue until we cannot traverse and in this case if we cannot traverse we have found an island. To prevent double counting we can use a boolean array to tracked visited islands. 

        rows = len(grid)
        cols = len(grid[0])
        visited = set()
        res = 0 
        def backtracking(r, c, visited):
            if r < 0 or c < 0 or r >= rows or c >= cols or (r, c) in visited or grid[r][c] == '0':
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









            

            




        
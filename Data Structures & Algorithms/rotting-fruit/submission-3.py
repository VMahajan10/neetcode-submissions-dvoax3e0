class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        #given fresh(1), rotten(2), empty(0)

        #Time it takes for all fruit to get rotten and if not we would return -1 

        #Traverse through neighbors in an adjacent manner. 

        #Traverse through neighbors --> BFS with a queue structure where we track every iteration than happens when a rotten fruit basically captures a fresh fruit.

        #when rooten catches fresh then the fresh fruit would be added to the queue as a rotten fruit 

        #After each iteration of the queue we would want to update the time in minutes inside the queue 

        #we want to have the first value inside the queue be a rotten fruit

        #we must count all of the fruit within the grid and store it in a variable. Basically when the execution with the queue we can basically track the count we have obtained all of the rotten fruit we were able to capture with the actual number of fruit and if they are different numbers then we return -1. 


        rows = len(grid)
        cols = len(grid[0])
        countFruit = 0
        self.actualFruit = 0  
        q = deque()
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    q.append((r, c))
                    countFruit += 1 
                    self.actualFruit += 1
                elif grid[r][c] == 1:
                    countFruit += 1 

        

        visited = set()
        time = 0 

        def isFruit(r, c):
            if r < 0 or c < 0 or r >= rows or c >= cols or (r, c) in visited or grid[r][c] == 0:
                return 

            if grid[r][c] == 1:
                self.actualFruit += 1 
                grid[r][c] = 2
                q.append((r, c))

        while q and self.actualFruit < countFruit:
            for i in range(len(q)):
                r, c = q.popleft()
                visited.add((r, c))
                isFruit(r + 1, c) 
                isFruit(r - 1, c)
                isFruit(r, c + 1)
                isFruit(r, c - 1)
            time += 1 

        
        if self.actualFruit == countFruit:
            return time

        else:
            return -1
                

                

                

                




                    

                





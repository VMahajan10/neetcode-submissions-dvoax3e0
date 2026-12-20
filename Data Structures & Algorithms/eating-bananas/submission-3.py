class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        res = 0 
        low = 1 
        high = max(piles)

        while low <= high:
            mid = (low + high)//2

            TotalTime = 0 
            for i in piles:
                if i % mid > 0:
                    TotalTime += ((int(i/mid)) + 1)
                
                else:
                    TotalTime += (int(i/mid))
            
            if TotalTime <= h:
                res = mid 
                high = mid - 1 

            else:
                low = mid + 1 

        return res


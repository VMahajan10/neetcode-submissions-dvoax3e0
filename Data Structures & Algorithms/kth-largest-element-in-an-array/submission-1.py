class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
       
        
        #negate nums vals in order to build max heap

        newNums = [-x for x in nums]

        h = newNums
        heapq.heapify(h)

        l = 0
        while l < k:
            val = heapq.heappop(h)
            if l == k - 1:
                return -1 * val 
            else:
                l = l + 1
                    




        


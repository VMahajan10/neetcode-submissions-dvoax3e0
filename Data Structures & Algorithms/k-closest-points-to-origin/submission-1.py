class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        #we know the equation for the k closest points to origin can be defined as 

        #k = sqrt((x)^2 + (y)^2)

        #so for each point we want to calculate k using the equation then return the k closest points by using a minHeap where we append a point for each pop until we reach k 


        #first calculate k for each point then append to minHeap
        minHeap = []
        for x,y in points:
            r = math.sqrt(x**2 + y**2)
            minHeap.append((r, x, y))

        #then heapify the min Heap 
        heapq.heapify(minHeap)

        #create a result list to store the top k values 
        res = []

        while len(res) < k:
            r, x, y = heapq.heappop(minHeap)
            res.append([x, y])

        return res
            




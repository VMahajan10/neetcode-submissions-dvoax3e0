class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        h = [-x for x in stones]
        heapq.heapify(h)

        while len(h) > 1:
            y = -1 * heapq.heappop(h)
            x = -1 * heapq.heappop(h)

            if y > x:
                z = y - x 
                heapq.heappush(h, -z)

        if len(h) == 0:
            return 0 

        else:
            if h[0] < 0:
                return -1 * h[0]
            return h[0]


        





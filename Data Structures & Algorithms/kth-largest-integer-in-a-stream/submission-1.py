class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.nums = nums
        self.k = k 

    def add(self, val: int) -> int:

        self.minHeap = []

        self.minHeap = self.nums
        self.minHeap.append(val)
        heapq.heapify(self.minHeap)

        while len(self.nums) > self.k:
            heapq.heappop(self.minHeap)

        return self.minHeap[0]
        




        

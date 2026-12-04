class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap = {}

        buckets = [[] for i in range(len(nums) + 1)]

        for num in nums: 
            hashmap[num] = hashmap.get(num, 0) + 1 

        for r, c in hashmap.items():
            buckets[c].append(r)

        res = []
        for i in range(len(buckets) - 1, 0, -1):
            for c in buckets[i]:
                res.append(c)
                if len(res) == k:
                    return res 
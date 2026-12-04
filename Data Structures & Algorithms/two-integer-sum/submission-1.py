class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}

        for r, c in enumerate(nums):
            if target - c in hashmap:
                return [hashmap[target - c], r]
            hashmap[c] = r

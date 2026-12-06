class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        x = set(nums)

        longest = 0 

        for num in x:
            y = num
            if y - 1 not in x:
                cur = 1 
                while y + 1 in x:
                    cur += 1 
                    y += 1
                longest = max(longest, cur)

        return longest



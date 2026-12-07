class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        nums = sorted(nums)

        res = []

        if nums[0] > 0:
            return []


        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                continue 

            l = i + 1 
            r = len(nums) - 1 

            while l < r:
                total = nums[l] + nums[r] + nums[i]

                if total > 0:
                    r -= 1 

                elif total < 0:
                    l += 1 

                else:
                    m = [nums[l], nums[r], nums[i]]
                    res.append(m)

                    r -= 1 
                    l += 1 

                    while l < r and nums[l] == nums[l - 1]:
                        l += 1 

        return res




                
            

        


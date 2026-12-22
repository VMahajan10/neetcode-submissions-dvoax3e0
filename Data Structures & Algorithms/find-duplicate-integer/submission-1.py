class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        
        fast = 0
        slow = 0

        while True:
            fast = nums[nums[fast]]
            slow = nums[slow]

            if fast == slow:
                break

        slowB = 0 
        while True:
            slow = nums[slow]
            slowB = nums[slowB]
            if slow == slowB:
                return slow 


        

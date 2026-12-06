class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        stack = []
        res = 0 

        for num in prices:
            if not stack:
                stack.append(num)

            else:
                if stack[-1] < num:
                    diff = num - stack[-1]
                    res = max(res, diff)

                else:
                    stack.append(num)

        return res        
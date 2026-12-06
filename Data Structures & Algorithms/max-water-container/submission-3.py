class Solution:
    def maxArea(self, heights: List[int]) -> int:
        a = 0
        b = len(heights) - 1
        res = 0 
        while a < b:

            height = min(heights[a], heights[b])
            length = b - a 
            area = height * length
            res = max(res, area)

            if heights[a] < heights[b]:
                a += 1 

            else:
                b -= 1 

        return res

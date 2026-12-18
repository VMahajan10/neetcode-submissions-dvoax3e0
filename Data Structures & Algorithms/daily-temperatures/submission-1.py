class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)

        stack = []
        stackInd = []

        for i in range(len(temperatures)):
            
            while stack and temperatures[i] > stack[-1]:
                d = stackInd[-1]
                diff = i - d 
                res[d] = diff 
                stack.pop()
                stackInd.pop()
            
            stack.append(temperatures[i])
            stackInd.append(i)

        return res

            




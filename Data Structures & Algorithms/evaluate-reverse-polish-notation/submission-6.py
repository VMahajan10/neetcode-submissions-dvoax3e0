class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for t in tokens:
            if t not in "+/-*":
                stack.append(int(t))
                continue 

            
            if t == "+":
                a = stack.pop()
                b = stack.pop()
                c = a + b 
                stack.append(c)
            
            elif t == "-":
                a = stack.pop()
                b = stack.pop()
                c = b - a
                stack.append(c)


            elif t == "*":
                a = stack.pop()
                b = stack.pop()
                c = b * a 
                stack.append(c)

            elif t == "/":
                a = stack.pop()
                b = stack.pop()

                c = b / a
                stack.append(int(c))

        return stack[-1]

            

                
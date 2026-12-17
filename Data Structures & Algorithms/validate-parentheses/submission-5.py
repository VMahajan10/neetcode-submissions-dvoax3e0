class Solution:
    def isValid(self, s: str) -> bool:
        
        stack = []

        hashmap = {"}": "{", ")": "(", "]" : "["}

        #(()



        for a in s:
            if a == "{" or a == "(" or a == "[":
                stack.append(a)

            elif a == "}" or a == ")" or a == "]":
                m = hashmap.get(a)

                if len(stack) != 0:
                    k = stack.pop()

                else:
                    return False

                if m != k:
                    return False 

        
        if len(stack) == 0:
            return True 

        else:
            return False 
         



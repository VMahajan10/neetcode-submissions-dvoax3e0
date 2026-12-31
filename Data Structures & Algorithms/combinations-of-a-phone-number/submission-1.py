class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        #Map each letter to a phone number 
        #Using a hashmap 

        #given up to 4 digits, we want to find combinations of the letters between the numbers given 

        #Use a hashmap to map characters with digits 
        #use DFS Backtracking to map the possible combinations for each numbers 

        if digits == "":
            return []

        res = []

        hashmap = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl", 
            "6": "mno",
            "7": "pqrs",
            "8": "tuv", 
            "9": "wxyz"
        }

   
        def dfs(i, j,  cur):
            if i >= len(digits):
                res.append(cur)
                cur = ""
                return 

            x = hashmap[digits[i]]
            if j >= len(x):
                return
            cur += x[j]
            dfs(i + 1, 0, cur)
            cur = cur[0: len(cur) - 1]
            dfs(i, j + 1, cur)

        dfs(0, 0, "")
        return res





            

            



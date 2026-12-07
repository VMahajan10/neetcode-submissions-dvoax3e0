class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        if len(s1) > len(s2):
            return False

        hashmap1 = {}

        for c in s1:
            hashmap1[c] = hashmap1.get(c, 0) + 1 

        l = 0 

        for r in range(len(s2)):
            if (r - l + 1) == len(s1):
                m = l
                hashmap2 = {}
                while m < r + 1:
                    hashmap2[s2[m]] = hashmap2.get(s2[m], 0) + 1 
                    m = m + 1 
                if hashmap2 == hashmap1:
                    return True 

                else:
                    l = l + 1 
        
        return False

                



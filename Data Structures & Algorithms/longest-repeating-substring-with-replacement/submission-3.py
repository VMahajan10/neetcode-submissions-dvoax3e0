class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        #AAAABABB

        hashmap = {}
        max_freq = 0 
        l = 0 
        longest = 0 

        for r in range(len(s)):
            hashmap[s[r]] = hashmap.get(s[r], 0) + 1

            max_freq = max(max_freq, hashmap[s[r]])

            while (r - l + 1) - max_freq > k:
                hashmap[s[l]] = hashmap.get(s[l], 0) - 1 
                l += 1 

            longest = max(longest, r - l + 1)

        return longest




 








class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        my_set = set()

        max_length = 0 
        r = 0 

        for i in range(len(s)):

            while (r< len(s) ) and s[r] not in my_set:
                my_set.add(s[r])
                r += 1

            max_length = max(max_length, r - i)
            my_set.remove(s[i])
        
        return max_length
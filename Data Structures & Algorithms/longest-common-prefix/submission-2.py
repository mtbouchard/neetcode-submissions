class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        # example 1: 'a' 'b' 'c' = none
        # example 2: 'bat' 'battle' 'bag'

        solution = ""
        for i in range(len(strs[0])):
            for word in strs:
                # if our pointer is beyond current
                if i == len(word) or word[i] != strs[0][i]:
                    return solution
            solution += strs[0][i]
        return solution
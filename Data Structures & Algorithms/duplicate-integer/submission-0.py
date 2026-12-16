class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        h = {}

        for num in nums:
            if num not in h:
                h[num] = 1
            else:
                h[num] += 1
            if h[num] == 2:
                return True
        return False
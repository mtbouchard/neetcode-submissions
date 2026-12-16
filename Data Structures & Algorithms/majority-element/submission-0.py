class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        from collections import defaultdict

        d = defaultdict(int)

        for n in nums:
            d[n] += 1
        
        return max(d, key=d.get)
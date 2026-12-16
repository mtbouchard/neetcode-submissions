class Solution:
    def maxAscendingSum(self, nums: List[int]) -> int:
        
        #1000, 1, 2,3 10000 

        res = nums[0]
        cur = res 
        for i in range(1, len(nums)):
            if not nums[i-1] < nums[i]:
                cur = 0 
            cur += nums[i]
            res = max(res, cur)
        return res

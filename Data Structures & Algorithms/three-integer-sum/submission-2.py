class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = [] 
        nums.sort()

        # loop over first value
        for i in range(len(nums)):
            # remove duplicates like [-1, -1, -1, 0, 2]
            if i > 0 and nums[i-1] == nums[i]:
                continue
            l = i + 1
            r = len(nums) - 1
            while l < r:
                s = nums[i] + nums[l] + nums[r]
                if s < 0:  # ie too small
                    l += 1
                elif s > 0:
                    r -= 1
                else:
                    res.append([nums[i], nums[l], nums[r]])
                    l += 1  
                    while (l < r and nums[l] == nums[l-1]):
                        l +=1
        return res
                
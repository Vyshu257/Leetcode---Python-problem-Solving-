class Solution:
    def maximumGap(self, nums: list[int]) -> int:
        l=[]
        nums = sorted(nums)
        if len(nums)<2:
            return 0
        else:
            for i in range(len(nums)):
                if i <len(nums)-1:
                    l.append(abs(nums[i+1]-nums[i]))
                else:
                    return max(l)
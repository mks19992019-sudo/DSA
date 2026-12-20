class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)

        total = 0

        for i in range(n-1):
            min_ = max_ = nums[i]
            for j in range(i+1,n):
                #total+= (max(nums[i:j+1])-min(nums[i:j+1]))
                min_ = min(min_,nums[j])
                max_ = max(max_,nums[j])
                total += max_-min_
                

        return total

        
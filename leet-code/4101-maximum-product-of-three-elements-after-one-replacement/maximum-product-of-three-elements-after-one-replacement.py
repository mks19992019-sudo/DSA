class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        first = 0
        sec =0

        for i in nums:
            val = abs(i)

            if val>first:
                sec = first
                first = val
            elif val > sec:
                sec = val
        return first*sec*10**5
      
        
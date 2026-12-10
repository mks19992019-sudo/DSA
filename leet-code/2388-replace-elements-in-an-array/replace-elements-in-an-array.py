class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        map = {}
        for i in range(len(nums)):
            map[nums[i]] = i
        for check, new in operations:
            indx = map[check]
            nums[indx] = new
            del map[check]
            map[new] = indx

        return nums
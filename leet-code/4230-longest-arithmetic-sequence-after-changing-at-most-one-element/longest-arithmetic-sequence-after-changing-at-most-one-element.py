from typing import List

class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        L = [1] * n
        for i in range(1, n):
            if i >= 2 and nums[i] - nums[i-1] == nums[i-1] - nums[i-2]:
                L[i] = L[i-1] + 1
            else:
                L[i] = 2

        R = [1] * n
        for i in range(n - 2, -1, -1):
            if i <= n - 3 and nums[i+1] - nums[i] == nums[i+2] - nums[i+1]:
                R[i] = R[i+1] + 1
            else:
                R[i] = 2

        ans = max(L)
        for i in range(n):
            if i >= 1:
                ans = max(ans, L[i-1] + 1)
            if i <= n - 2:
                ans = max(ans, R[i+1] + 1)
            if 1 <= i <= n - 2:
                diff = nums[i+1] - nums[i-1]
                if diff % 2 == 0:
                    d = diff // 2
                    left = L[i-1] if i >= 2 and nums[i-1] - nums[i-2] == d else 1
                    right = R[i+1] if i + 2 < n and nums[i+2] - nums[i+1] == d else 1
                    ans = max(ans, left + 1 + right)

        return min(ans, n)
# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        l = 1
        r = n
        first_bad = n

        while l<=r:
            mid = int((l+r)/2)
            if isBadVersion(mid):
                first_bad = mid
                r = mid-1
            else:
                l = mid+1
        return first_bad

                

        
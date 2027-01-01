# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        left = 1
        right = n
        while right>=left:
            mid = (left+right)//2
            print(left,right,mid)
            if isBadVersion(mid) == False:
                left = mid+1
                print(False,mid)
            else:
                right = mid-1
                ans = mid
                print(True,mid)
        return ans
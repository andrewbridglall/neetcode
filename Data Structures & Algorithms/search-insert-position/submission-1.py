class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        # binary search
        l,r = 0, len(nums)-1
        # init vars
        while l <= r:
            m = (l+r)//2
            if target == nums[m]:
                return m
            elif target < nums[m]:
                r = m-1
                continue
            elif target > nums[m]:
                l = m+1
                continue
        # return index
        return l
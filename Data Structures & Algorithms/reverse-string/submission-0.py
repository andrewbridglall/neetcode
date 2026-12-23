class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        # init l,r ptrs
        l, r = 0, len(s)-1
        # while l < r
        while l < r:
        # swap l and r
            tmp = s[l]
            s[l] = s[r]
            s[r] = tmp
            l +=1
            r -=1
        
class Solution:
    def validPalindrome(self, s: str) -> bool:
        # single pass
        l, r = 0, len(s)-1
        while l < r:
            if s[l] == s[r]:
                l, r = l+1, r-1
                continue
            # elif neq
            elif s[l] != s[r]:
                l1 = l2 = l
                r1 = r2 = r
                # advance only l
                l1 = l1+1
                while l1 < r1:
                    if s[l1] == s[r1]:
                        l1, r1 = l1+1, r1-1
                        continue
                    elif s[l1] != s[r1]:
                        break
                if l1 >= r1:
                     return True
                # advance only r
                r2 = r2-1
                while l2 < r2:
                    if s[l2] == s[r2]:
                        l2,r2 = l2+1, r2-1
                        continue
                    elif s[l2] != s[r2]:
                        return False
                return True
        return True
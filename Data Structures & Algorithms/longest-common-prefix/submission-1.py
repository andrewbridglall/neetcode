class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        # init pointer to index i = 0
        i = 0
        flag = False
        # edge case if strs is 0 or 1
        if not strs:
            return ""
        if len(strs) == 1:
            return strs[0]
        # outer while loop true
        while True:
        # iterate through all strs
            for j in range(len(strs)-1):
        # compare adj strs at index i
        # if match continue inner loop
        # if mismatch or oob break
                if len(strs[j]) == i or len(strs[j+1]) == i:
                    flag = True
                    break
                elif strs[j][i] != strs[j+1][i]:
                    flag = True
                    break
            if flag:
                break
            i += 1
        # return prefix from s[0][:i]
        return strs[0][:i]
        # time - iterating through all chars of all strs - mn
        # space - 1
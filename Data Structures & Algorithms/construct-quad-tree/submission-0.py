"""
# Definition for a QuadTree node.
class Node:
    def __init__(self, val=False, isLeaf=False, topLeft=None, topRight=None, bottomLeft=None, bottomRight=None):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight
"""

class Solution:
    def construct(self, grid: List[List[int]]) -> 'Node':
        # init vars
        # make dfs
        def dfs(r,c,n):
            # base case - is a leaf node - ret leaf
            # if n eq 1 - smallest square - is a leaf with value
            if n == 1:
                return Node(isLeaf=True, val=grid[r][c])
            # elif iterate thru grid and check for eq
            gridEq = True
            for i in range(r, r+n):
                for j in range(c, c+n):
                    if grid[r][c] != grid[i][j]:
                        gridEq = False
                        break
                if not gridEq:
                    break
            if gridEq:
                return Node(isLeaf=True, val=grid[r][c])
            
            # if we made it here, not a leaf, assign any val true/false both work
            root = Node(isLeaf=False, val=True)
            # recursive case - not a leaf, recurse and build children
            root.topLeft = dfs(r,c, n//2)
            root.topRight = dfs(r,c+n//2, n//2)
            root.bottomLeft = dfs(r+n//2, c, n//2)
            root.bottomRight = dfs(r+n//2, c+n//2, n//2)
            # return root
            return root
        # run dfs
        # return root
        return dfs(0,0, len(grid))
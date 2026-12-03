# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.data = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root):
        #your code goes here

        def solve(root):

            if root == None: return 0

            left = 1 + solve(root.left)
            right = 1 + solve(root.right)
            return max(left, right)

        return solve(root)
        
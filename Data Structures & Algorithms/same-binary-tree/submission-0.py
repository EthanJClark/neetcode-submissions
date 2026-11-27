# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        
        curr_p = p
        curr_q = q
        
        if curr_p and curr_q:
            if curr_p.val != curr_q.val:
                return False
            left = self.isSameTree(curr_p.left, curr_q.left)
            right = self.isSameTree(curr_p.right, curr_q.right)

            return (left and right)

        return False if curr_p != curr_q else True
        
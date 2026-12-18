# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        if len(preorder) == 0:
            return None
        
        root_val = preorder[0]
        root = TreeNode(root_val)
        mid = inorder.index(root_val)
        left_size = mid
        root.left = self.buildTree(preorder[1 : left_size+1], inorder[:mid])
        root.right = self.buildTree(preorder[left_size+1 : ], inorder[mid+1:])

        return root
        
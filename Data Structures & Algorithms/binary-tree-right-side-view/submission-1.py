# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:

        result = []

        def preOrder(root,level):
            if not root:
                return 
            if len(result) == level:
                result.append(root.val)
            preOrder(root.right,level+1)
            preOrder(root.left,level+1)
        preOrder(root,0)
        return result
        
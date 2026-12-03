# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        def build(prestart,preend,instart,inend):
            if(prestart>preend):
                return None

            root_value=preorder[prestart]
            root=TreeNode(root_value)
            root_index=inorder.index(root_value)
            left_size=root_index-instart
            root.left=build(prestart+1,prestart+left_size,instart,root_index-1)
            root.right=build(prestart+left_size+1,preend,root_index+1,inend)
            return root

        return build(0,len(preorder)-1,0,len(inorder)-1)
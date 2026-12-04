# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:
        queue=deque([])
        level=[]
        def build(root):
            if(root is None):
                return level
            c=0
            queue=deque([root])
            while queue:
                arr=[]
                c+=1
                for i in range(len(queue)):
                    node=queue.popleft()
                    arr.append(node.val)
                    if(node.left):
                        queue.append(node.left)
                    if(node.right):
                        queue.append(node.right)
                if(c%2==0):
                    arr=arr[::-1]
                    level.append(arr)
                else:
                    level.append(arr)
        build(root)
        return level
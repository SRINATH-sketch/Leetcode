# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def verticalTraversal(self, root: TreeNode | None) -> list[list[int]]:
        cols=defaultdict(list)
        def build(root):
            if(root is None):
                return []
            queue=deque([(root,0,0)])
            while queue:
                node,col,row=queue.popleft()
                cols[col].append((row,node.val))
                if(node.left):
                    queue.append((node.left,col-1,row+1))
                if(node.right):
                    queue.append((node.right,col+1,row+1))
        build(root)
        result=[]
        for i in sorted(cols):
            elements=sorted(cols[i])
            result.append([val for row,val in elements])
        return result
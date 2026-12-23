# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        result = []

        def bfs(node):
            q = deque()

            if node:
                q.append(node)
            
            while len(q) > 0:
                temp = []
                for i in range(len(q)):
                    curr = q.popleft()
                    temp.append(curr.val)
                    if curr.left:
                        q.append(curr.left)
                    if curr.right:
                        q.append(curr.right)
                result.append(temp)
        
        bfs(root)
        return result
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:
        from collections import deque

        if not root:
            return []

        q=deque([root])
        ans=[]
        count=0

        while(q):
            count +=1
            level=len(q)
            current=[]
            

            for _ in range(level):
                node=q.popleft()
                current.append(node.val)

                if node.left:
                    q.append(node.left)

                if node.right:
                    q.append(node.right)

            if count%2==0:
                current.reverse()

            ans.append(current)

        return ans


                

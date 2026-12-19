class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        
        def dfs(root):
            if not root:
                return None
            
            if key > root.val:
                root.right = dfs(root.right)
            
            elif key < root.val:
                root.left = dfs(root.left)
            
            else:
                if not root.left:
                    return root.right
                if not root.right:
                    return root.left
                
                tmp = root.right
                while tmp.left:
                    tmp = tmp.left
                
                root.val = tmp.val
                root.right = self.deleteNode(root.right, tmp.val)
            
            return root   
        
        return dfs(root)
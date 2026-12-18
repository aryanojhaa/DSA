class Solution:
    def inorder(self, node, arr):
        if not node:
            return
        
        self.inorder(node.left, arr)
        arr.append(node)
        self.inorder(node.right, arr)

    def recoverTree(self, root: TreeNode | None) -> None:
        # Do not return anything, modify root in-place instead.

        arr = []
        self.inorder(root, arr)

        sorted_values = []
        for node in arr:
            sorted_values.append(node.val)

        sorted_values.sort()

        for i in range(len(arr)):
            if arr[i].val != sorted_values[i]:
                arr[i].val = sorted_values[i]
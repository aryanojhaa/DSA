class Solution:
    def convertBST(self, root: Optional[TreeNode]) -> Optional[TreeNode]:

        arr = []
        sums = 0

        self.inorder(root, arr)

        for i in range(len(arr) - 1, -1, -1):
            sums += arr[i]
            arr[i] = sums

        self.index = 0
        self.update(root, arr)

        return root

    def inorder(self, root, arr):
        if not root:
            return

        self.inorder(root.left, arr)
        arr.append(root.val)
        self.inorder(root.right, arr)

    def update(self, root, arr):
        if not root:
            return

        self.update(root.left, arr)

        root.val = arr[self.index]
        self.index += 1

        self.update(root.right, arr)
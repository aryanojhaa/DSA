class Solution:
    def bstFromPreorder(self, preorder: list[int]) -> TreeNode | None:
        return self.build(preorder, 0, len(preorder) - 1)

    def build(self, preorder, start, end):

        if start > end:
            return None

        root = TreeNode(preorder[start])
        i = start + 1

        while i <= end and preorder[i] < root.val:
            i += 1

        root.left = self.build(preorder, start + 1, i - 1)
        root.right = self.build(preorder, i, end)

        return root
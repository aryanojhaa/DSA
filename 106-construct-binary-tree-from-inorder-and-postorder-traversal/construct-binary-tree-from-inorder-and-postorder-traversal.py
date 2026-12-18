class Solution:
    def buildTree(self, inorder: List[int], postorder: List[int]) -> Optional[TreeNode]:
        # If either of the input lists are empty, the tree is empty, so return None
        if not inorder or not postorder:
            return None

        # Initialize indices to the last elements of the inorder and postorder traversals
        ip = len(inorder) - 1
        pp = len(postorder) - 1

        # Create an empty stack to help us build the binary tree
        st = []
        # Initialize prev to None since we haven't processed any nodes yet
        prev = None
        # Create the root node using the last element in the postorder traversal
        root = TreeNode(postorder[pp])
        # Push the root onto the stack and move to the next element in the postorder traversal
        st.append(root)
        pp -= 1

        while pp >= 0:
            while st and st[-1].val == inorder[ip]:
                prev = st.pop()
                ip -= 1
            new_node = TreeNode(postorder[pp])
            if prev:
                prev.left = new_node
            elif st:
                curr_top = st[-1]
                curr_top.right = new_node
            st.append(new_node)
            prev = None
            pp -= 1
        return root
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        def buildTree(self, preorder, inorder):
            inorder_index = {v: i for i, v in enumerate(inorder)}
            pre_index = 0 # we know that root is always first in preorder as it is root->left->right
            def buid(start, end):
                nonlocal pre_index
                if start>end:
                    return None
                root_val = preorder[pre_index]
                root = TreeNode(root_val)
                pre_index += 1
                mid = inorder_index[root_val] # as we know the root, left of it is left subtree and same for right
                root.left = self.build(start, mid-1) # from 0th index of inorder list to root node -1
                root.right = self.build(mid+1, end) # from root node + 1 till end of inorder list
                return root
            self.build(0, len(inorder)-1)


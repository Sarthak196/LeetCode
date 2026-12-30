class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
    def maxPathSum(self, root):
        max_sum = float('-inf')
        def dfs(node):
            nonlocal max_sum
            if not node:
                return 0
            left_max = max(dfs(node.left), 0) # let negative path sum be 0, we don't want to include it in the path
            right_max = max(dfs(node.right), 0)
            max_sum = max(max_sum, left_max + right_max + node.val) # update the global max_sum if the current path sum is greater
            return max(left_max, right_max) + node.val # return the max path sum including the current node and one of its subtrees
        dfs(root)
        return max_sum
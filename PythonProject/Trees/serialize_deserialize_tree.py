class TreeNode(object):
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None
class Codec:

    def serialize(self, root):
        """Encodes a tree to a single string.
        
        :type root: TreeNode
        :rtype: str
        """
        res = []
        def preorder(node): # store the value in preorder format. Append None for every childless node
            if not node:
                res.append("None")
            res.append(str(node.val))
            preorder(node.left)
            preorder(node.right)
        preorder(root)
        return ",".join(res)

    def deserialize(self, data):
        """Decodes your encoded data to tree.
        
        :type data: str
        :rtype: TreeNode
        """
        values = iter(data.split(","))
        def build():
            val = next(values)
            if val == "None":
                return None
            node = TreeNode(val) # as the serialized data was in preorder, we get the root first and then left and right
            node.left = build()
            node.right = build()
            return node
        return build()

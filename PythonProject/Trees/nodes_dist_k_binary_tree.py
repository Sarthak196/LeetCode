from collections import deque
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    def distanceK(self, root, target, k):
        parent = {}
        def getparent(node, par):
            if node is None:
                return None
            parent[node] = par # keep record of each node's parents
            getparent(node.left, par)
            getparent(node.right, par)
        getparent(root, None)
        queue = deque([target])
        visited = {target}
        distance = 0
        while queue:
            if distance == k:
                return [node.val for node in queue]
            size = len(queue)
            for _ in range(size):
                node = queue.popleft()
                neighbours = [parent[node], node.left, node.right] # get the node's neighbours
                for neighbour in neighbours:
                    if neighbour and neighbour not in visited:
                        queue.append(neighbour)
                        visited.add(neighbour)
            distance+=1
        return []
    
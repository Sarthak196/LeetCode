"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

from typing import Optional
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        old_to_new = {} # create a mapping from original node to cloned node

        def dfs(node):
            if node in old_to_new:
                return old_to_new[node]
            
            clone = Node(node.val) # create a new node with the same value as the original node
            old_to_new[node] = clone

            for neighbor in node.neighbors:
                clone.neighbors.append(dfs(neighbor)) # recursively clone the neighbors and add them to the cloned node's neighbors list
            return clone

        if node is None:
            return None # if the input node is None, return None
        
        return dfs(node)
        
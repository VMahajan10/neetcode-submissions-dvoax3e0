# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        
        #path can either be the longest branch from a left or right side of a branch from a node 

        #Path can wrap around a node 

        #Look at possible paths from each node 

        res = 0 
        def dfs(node):
            nonlocal res 
            #Look at largest left and right paths
            if not node:
                return 0

            left = dfs(node.left)
            right = dfs(node.right)

            #Calculate how long is wrapping left and right branches across node and see if they are greater than current result 
            res = max(res, left + right)

            #Calculate if the longest path exists in a left or right side of a tree then return its count as we need to update count 
            return 1 + max(left, right)
            

            

    
            

        dfs(root)
        return res

            
           










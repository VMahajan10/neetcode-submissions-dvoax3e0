# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        #We want to traverse until we find and see if the subroot is in the tree or we traverse the tree and there is nothing at all 

        #then we want to call a smaller sub function that compares the nodes of each subsection in that tree starting by comparing current node with root of subRoot 

        #First check to see if there is even a subRoot 
        if not subRoot:
            return True 

        #then knowing a subRoot is there check to see if we have a root as if not this is guaranteed False

        if not root:
            return False 


        #then we will create a method that compares the current node and its tree with the subRoot

        if self.isSameTree(root, subRoot):
            return True 

        #then if not at that node iterate down to the tree(by checking its left and right sides, we only want to return true if either one is valid)

        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)

    #create function to compare the nodes of the tree 
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]):
        if not p and not q:
            return True 

        elif not p or not q:
            return False 

        elif p.val != q.val:
            return False 

        else:
            return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
        

        




        
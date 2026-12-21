# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if not root:
            return 0 
        
        res = 1 
        q = deque()
        q.append(root)

        maxVal = deque()
        maxVal.append(root)

        while q:
            node = q.popleft()
            theVal = maxVal.popleft()
            if node.left:
                if theVal.val <= node.left.val:
                    res += 1
                    maxVal.append(node.left)
                else:
                    maxVal.append(theVal)

                q.append(node.left)

            if node.right:
                if theVal.val <= node.right.val:
                    res += 1 
                    maxVal.append(node.right)

                else:
                    maxVal.append(theVal)

                q.append(node.right)

        
        return res

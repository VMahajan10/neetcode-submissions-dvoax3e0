"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        NodeToMap = {None: None}

        cur = head 
        while cur:
            NodeToMap[cur] = Node(cur.val)
            cur = cur.next 

        dummy = head
        while dummy:
            k = NodeToMap[dummy] 
            k.next = NodeToMap[dummy.next]
            k.random = NodeToMap[dummy.random]
            dummy = dummy.next 
        return NodeToMap[head]
        
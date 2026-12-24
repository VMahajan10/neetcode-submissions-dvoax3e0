# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = head 
        fast = head.next

        while fast and fast.next:
            slow = slow.next 
            fast = fast.next.next 

        cur = slow.next 
        prev = slow.next = None 
        while cur != None:
            m = cur.next 
            cur.next = prev 
            prev = cur 
            cur = m 

        k = head 
        x = prev
        while x != None: 
            m = k.next
            n = x.next 

            k.next = x
            x.next = m 

            k = m 
            x = n 

        


        




        


        
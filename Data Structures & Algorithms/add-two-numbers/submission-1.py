# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        carry = 0
        cur = ListNode(0)
        dummy = cur 

        while l1 or l2 or carry:
            val1 = 0 
            if l1:
                val1 = l1.val

            val2 = 0 
            if l2:
                val2 = l2.val

            sumVal = val1 + val2 + carry 

            carry = sumVal // 10 

            remainder = sumVal % 10 

            dummy.next = ListNode(remainder)
            dummy = dummy.next 

            if l1:
                l1 = l1.next 
            else:
                l1 = None 

            if l2:
                l2 = l2.next 

            else:
                l2 = None 

        return cur.next




            

        
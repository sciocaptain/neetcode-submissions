# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        if not l1:
            return l2
            
        head = l1
        prev = None
        remainder = 0

        def helper(node1, node2, remainder):
            val1 = node1.val if node1 else 0
            val2 = node2.val if node2 else 0

            summation = val1 + val2 + remainder
            return summation % 10, summation // 10 #val and remainder
        
        while l1 or l2:
            val, remainder = helper(l1, l2, remainder)
            
            if l1:
                l1.val = val
                prev = l1
                l1 = l1.next
            else:
                l2.val = val
                prev.next = l2
                prev = prev.next
            if l2:
                l2 = l2.next
        
        if remainder:
            prev.next = ListNode(remainder)

        return head
            
            
            
            
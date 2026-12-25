# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        count = 0
        curr = head
        while curr:
            curr = curr.next
            count += 1

        dummy = ListNode(0, head)
        curr = dummy
        steps = count - n

        if steps == 0:
            return head.next

        for _ in range(steps):
            curr = curr.next

        curr.next = curr.next.next
        return head

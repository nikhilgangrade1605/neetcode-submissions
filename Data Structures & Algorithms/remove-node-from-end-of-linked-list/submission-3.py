# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        x = head
        y = head
        
        for _ in range(n):
            y = y.next

        if y == None:
            return head.next

        while y.next is not None:
            x = x.next
            y = y.next 

        x.next = x.next.next

        return head
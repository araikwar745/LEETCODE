# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        s=head
        f=head
        for _ in range(n):
            if f is not None:
                f=f.next
        if f==None:
            return head.next
        while f.next is not None:
            s=s.next
            f=f.next
        s.next=s.next.next
        return head
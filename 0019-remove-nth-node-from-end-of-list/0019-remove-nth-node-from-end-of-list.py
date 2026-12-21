# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        l=0
        temp=head
        while temp is not None:
            temp=temp.next
            l+=1
        if l==n:
            nh=head.next
            del head
            return nh
        pts=l-n
        c=1
        temp=head
        while c<pts:
            temp=temp.next
            c+=1
        temp.next=temp.next.next
        return head
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        c = 0
        dummy = ListNode()
        cur = dummy
        while l1 or l2:
            cur.next = ListNode()
            t = c
            if l1:
                t += l1.val
                l1 = l1.next
            if l2:
                t += l2.val
                l2 = l2.next
            if t > 9:
                c = 1
                t -= 10
            else:
                c = 0
            cur.next.val = t
            cur = cur.next
        if c > 0:
            cur.next = ListNode(val=c)
        return dummy.next

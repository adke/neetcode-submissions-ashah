# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertGreatestCommonDivisors(self, head: Optional[ListNode]) -> Optional[ListNode]:
        def GCD(a, b):
            if a < b:
                a, b = b, a
            # make sure a is always greater than b
            while b != 0:
                a, b = b, a % b
            return a

        curr = head
        while curr.next:
            a = curr.val
            b = curr.next.val
            res = GCD(a,b)
            newNode = ListNode(res, curr.next)
            curr.next = newNode
            curr = curr.next.next

        return head
        
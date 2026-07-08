# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        ans = ListNode()
        cur = ans
        cr = 0
        while l1 or l2 or cr:
            n1 = l1.val if l1 else 0
            n2 = l2.val if l2 else 0
            s = (n1 + n2 + cr) % 10
            cr = (n1 + n2 + cr) // 10

            cur.next = ListNode(s)
            cur = cur.next

            l1 = l1.next if l1 else l1
            l2 = l2.next if l2 else l2
            print(cur.val, cr)
        
        return ans.next

        
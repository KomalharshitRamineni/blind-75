"""
19. Remove Nth Node From End of List · https://leetcode.com/problems/remove-nth-node-from-end-of-list/
2026-12-12 · 30m · skeleton: ll-dummy, ll-reverse
O(n) time / O(1) space — Traversing through list till node is found, no extra memory used apart from recursive implementation where call stack takes memory
"""


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        

        def findNth(cur):

            if not cur.next:
                return (cur, 1)

            nxt, nxtn = findNth(cur.next)
            curn = nxtn + 1

            if curn == n:
                return (cur, curn)

            return (nxt, curn)


        nthNode, _ = findNth(head)
        dummy = ListNode()
        dummy.next = head

        prev, cur = dummy, head

        while cur:

            if cur == nthNode:
                nxt = cur.next
                cur.next = None
                prev.next = nxt
                cur = nxt

            else:

                nxt = cur.next
                prev = cur
                cur = nxt
            
        return dummy.next


        # In order to get to nth node, there are other methods instead of traversing whole and counting back
        # We can also take n as the difference between two pointers, then traverse both until right meets the end
        # That way we also know what the nth node is becuase there is a difference of n between the two pointers
        
        # dummy = ListNode(0, head)
        # left, right = dummy, head

        # while n > 0:
        #     right = right.next
        #     n -= 1

        # while right:
        #     right = right.next
        #     left = left.next

        # nxt = left.next
        # left.next = left.next.next
        # nxt.next = None

        # return dummy.next





        






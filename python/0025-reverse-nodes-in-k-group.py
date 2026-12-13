"""
25. Reverse Nodes in k-Group · https://leetcode.com/problems/reverse-nodes-in-k-group/
2026-12-13 · 30m · skeleton: ll-reverse, ll-dummy
O(n) time / O(1) space — We traverse through once to segment and if we reverse then we go through n nodes in total resulting in 2n time complexity
"""

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        
        def reverse(node):
            prev, cur = None, node
            while cur:
                nxt = cur.next
                cur.next = prev
                prev = cur
                cur = nxt

            return prev


        def segment(node):
            n = 1
            cur = node

            while n < k and cur.next:
                n += 1
                cur = cur.next

            if cur:
                nxt = cur.next
                cur.next = None
            else:
                nxt = None


            return (node, nxt, n)

        dummy = ListNode()
        new_list, cur = ListNode(), head
        dummy.next = new_list

        while cur:

            seg, nxt, n = segment(cur)

            if n < k:
                new_list.next = seg
            else:
                new_list.next = reverse(seg)

            while new_list.next:
                new_list = new_list.next

            cur = nxt
 
        return dummy.next.next


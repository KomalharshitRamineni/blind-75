"""
143. Reorder List · https://leetcode.com/problems/reorder-list/
2026-12-10 · 30m · skeleton: tp-fast-slow, ll-reverse, ll-dummy
O(n) time / O(1) space — We loop through the list twice
"""




# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

from collections import deque

class Solution:
    def reorderList(self, head: ListNode | None) -> None:



        """
        Do not return anything, modify head in-place instead.
        """


        def reverse(node):

            prev, cur = None, node

            while cur:

                nxt = cur.next
                cur.next = prev
                prev = cur
                cur = nxt
            
            return prev


        slow, fast = head, head.next

        while fast and fast.next:

            slow = slow.next
            fast = fast.next.next

        second = slow.next
        slow.next = None


        first = head
        second = reverse(second)
        
        cur = ListNode()

        while first and second:
            nxt1 = first.next
            first.next = None
            cur.next = first
            first = nxt1

            cur = cur.next

            nxt2 = second.next
            second.next = None
            cur.next = second
            second = nxt2

            cur = cur.next

        if first:
            cur.next = first






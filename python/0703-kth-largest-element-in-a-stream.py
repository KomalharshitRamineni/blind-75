"""
703. Kth Largest Element in a stream · https://leetcode.com/problems/kth-largest-element-in-a-stream/
2026-12-01 · 12m · skeleton: heap-topk
O(nlog(k)) time / O(k) space — find operation amortised is constant and we are looping through all edges performing union
"""

import heapq

class KthLargest:

    def __init__(self, k: int, nums: list[int]):
        self.minHeap = []
        self.k = k
        for num in nums:

            heapq.heappush(self.minHeap, num)
            if len(self.minHeap) > self.k:
                heapq.heappop(self.minHeap)
        

    def add(self, val: int) -> int:
        
        heapq.heappush(self.minHeap, val)
        if len(self.minHeap) > self.k:
            heapq.heappop(self.minHeap)
        return self.minHeap[0]


# Your KthLargest object will be instantiated and called as such:
# obj = KthLargest(k, nums)
# param_1 = obj.add(val)

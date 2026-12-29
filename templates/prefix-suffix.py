"""
prefix-suffix 

Trigger: each index needs information from everything on its left and everything on its right, and each side can be built up one element at a time (e.g. the sum of everything except that index). Complexity: O(n) time · O(n) space
"""

def prefix_suffix(arr):

    n = len(arr)
    prefix = [0] * (n+1)          # prefix[i]: everything before i (1s when multiplying)
    suffix = [0] * (n+1)          # suffix[i]: everything from i to the end

    for i in range(n):
        prefix[i+1] = arr[i] + prefix[i]

    for i in range(n-1, -1, -1):
        suffix[i] = arr[i] + suffix[i+1]

    res = [0] * n
    for i in range(len(arr)):
        res[i] = prefix[i] + suffix[i+1]

    return res

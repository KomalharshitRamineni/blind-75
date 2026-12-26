"""
2707. Extra Characters in a String · https://leetcode.com/problems/extra-characters-in-a-string/
2026-12-26 · 30m · skeleton: trie, dp
O(n^2 + T) time / O(N + T) space - We solve each sub probelm once and per subproblem we compare with minimum of remaining sub probelms
"""



class TrieNode:
    def __init__(self):
        self.children = {}
        self.end = False

class Trie:

    def __init__(self, words):
        self.root = TrieNode()

        for word in words:
            cur = self.root 
            for char in word:
                if char not in cur.children:
                    cur.children[char] = TrieNode()
                cur = cur.children[char]
            
            cur.end = True



class Solution:
    def minExtraChar(self, s: str, dictionary: List[str]) -> int:
        
        trie = Trie(dictionary).root

        def dfs(i, cache):
            
            if i in cache:
                return cache[i]

            if i == len(s):
                return 0

            res = 1 + dfs(i + 1, cache)
            cur = trie
            for j in range(i, len(s)):
                

                if s[j] in cur.children:
                    cur = cur.children[s[j]]
                    if cur.end:
                        res = min(res, dfs(j+1, cache))
                else:
                    break
                

            cache[i] = res

            return cache[i]

        return dfs(0, {})
            

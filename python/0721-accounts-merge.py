"""
721. Accounts Merge · https://leetcode.com/problems/accounts-merge/
2026-12-14 · 30m · skeleton: union-find
O(E log E + E · α(N)) time / O(N + E) space — N accounts, E emails: one union per email with the first account that had it, then sorting each merged list
"""

from collections import defaultdict

class Solution:
    def accountsMerge(self, accounts: list[list[str]]) -> list[list[str]]:


        account_parents = [n for n in range(len(accounts))]
        account_rank = [1] * len(accounts)

        def find(a):
            cur = a
            while account_parents[cur] != cur:
                account_parents[cur] = account_parents[account_parents[cur]]
                cur = account_parents[cur]

            return cur

        def union(a, b):
            A, B = find(a), find(b)

            if A == B:
                return

            if account_rank[A] <= account_rank[B]:
                account_parents[A] = B
                account_rank[B] += account_rank[A]
            else:
                account_parents[B] = A
                account_rank[A] += account_rank[B]

            return


        email_map = {}


        for account_id, account in enumerate(accounts):
            for email in account[1:]:

                if email in email_map:
                    #We want to union 
                    union(email_map[email], account_id)
                else:
                    email_map[email] = account_id



        merged_accounts = defaultdict(set)

        for account_id, account in enumerate(accounts):
            parent = find(account_id)
            emails = accounts[account_id][1:]
            for email in emails:
                merged_accounts[parent].add(email)


        res = []
        for key, values in merged_accounts.items():
            name = accounts[key][0]
            emails = list(sorted(values))
            res.append([name] + emails)

        return res

"""
271. Encode and Decode Strings · https://leetcode.com/problems/encode-and-decode-strings/
2026-12-20 · 30m · skeleton: none
O(n) time / O(n) space, n the total characters; bottleneck is copying each character once. A length and a delimiter before each word does the same in one pass
"""


class Solution:

    def encode(self, strs: List[str]) -> str:


        out = ""
        i = 0
        for word in strs:

            if len(word) != 0:

                out += (str(i) + '-' + str(i +(len(word)-1))) + ','
                i = i + len(word)

            else:

                out += '-,'

        out += '!'

        for word in strs:
            out += word



        return out


        """

        Input: strs = ["Hello", "", "Hello"]
        ""

        0-4,-,5-9, ! HelloHello

        -,!


        """

    def decode(self, s: str) -> List[str]:

        if s[0] == '!':
            return []


        split = s.find('!')
        header = s[0:split-1]
        payload = s[split+1:]
        header = header.split(',')

        res = []

        for enc in header:
            positions = enc.split('-')
            if positions[0] != '':
                start, end = int(positions[0]), int(positions[1])
                res.append(payload[start:end+1])
            else:
                res.append("")

        return res

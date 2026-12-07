"""
Given two strings s and t, return true if s is a subsequence of t, or false otherwise.

A subsequence of a string is a new string that is formed from the original string by deleting some
    (can be none) of the characters without disturbing the relative positions of the remaining
    characters. (i.e., "ace" is a subsequence of "abcde" while "aec" is not).

Example 1:
    Input: s = "abc", t = "ahbgdc"
    Output: true

Example 2:
    Input: s = "axc", t = "ahbgdc"
    Output: false

Constraints:
    - 0 <= s.length <= 100
    - 0 <= t.length <= 10**4
    - s and t consist only of lowercase English letters.

Follow up: Suppose there are lots of incoming s, say s1, s2, ..., sk where k >= 10**9, and you want
    to check one by one to see if t has its subsequence. In this scenario, how would you change your
    code?

A:
    can len(s) > len(t)?
        yes
    can s or t be empty
        yes
    alphanumeric?
        only lowercase
    repeats
        don't matter
    s == t
        possible, solve the same way

D:
                012        012345
    Input: s = "abc", t = "ahbgdc"
    curr = 0, s[0] = 'a'
    tindex = 0, curr = 0
        t[tindex] == s[curr]? yes, curr++, tindex++, curr == len(s)? no
    tindex = 1, curr = 1
        t[tindex] == s[curr]? no, tindex++
    tindex = 2, curr = 1
        t[tindex] == s[curr]? yes, curr++, tindex++, curr == len(s)? no
    tindex = 3, curr = 2
        t[tindex] == s[curr]? no, tindex++
    tindex = 4, curr = 2
        t[tindex] == s[curr]? no, tindex++
    tindex = 5, curr = 2
        t[tindex] == s[curr]? yes, tindex++
    tindex == len(t) break

    curr == len(s)? yes

P:
    si = 0
    for ti in range(len(t)):
        if s[si] == t[ti]:
            si++
            if si == len(s):
                return true
        ti++
    return true if curr == len(s) else false

O:
    time: O(m) where m is the size of t
    spac: O(1)

T:
    "abc", "ahbgdc" True
    "axc", "ahbgdc" False
    "a", "a", True
    "a", "b", False
    "a", "bab", True
    "a", "aba", True
    "b", "bab", True
    "b", "aba", True
    "c", "bab", False
    "c", "aba", False
    "c", "caba", True
    "c", "abac", True
    "c", "acba", True
"""


class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        if not s:
            return True

        si = 0
        for ti in range(len(t)):
            if s[si] == t[ti]:
                si += 1
                if si == len(s):
                    return True
            ti += 1
        return True if si == len(s) else False


cases = [
    (("abc", "ahbgdc"), True),
    (("axc", "ahbgdc"), False),
    (("a", "a"), True),
    (("a", "b"), False),
    (("a", "bab"), True),
    (("a", "aba"), True),
    (("b", "bab"), True),
    (("b", "aba"), True),
    (("c", "bab"), False),
    (("c", "aba"), False),
    (("c", "caba"), True),
    (("c", "abac"), True),
    (("c", "acba"), True),
    (("", "ahbgdc"), True),
]

sol = Solution()
for case, expected in cases:
    assert (
        got := sol.isSubsequence(*case)
    ) == expected, f"Failed case ({case}) - expecting ({expected}), got ({got})."

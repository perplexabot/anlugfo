"""
Given two strings a and b, return the length of the longest uncommon subsequence between a and b.
    If no such uncommon subsequence exists, return -1.

An uncommon subsequence between two strings is a string that is a of exactly one of them.

Example 1:
    Input: a = "aba", b = "cdc"
    Output: 3
    Explanation: One longest uncommon subsequence is "aba" because "aba" is a subsequence of "aba"
        but not "cdc".
    Note that "cdc" is also a longest uncommon subsequence.

Example 2:

    Input: a = "aaa", b = "bbb"
    Output: 3
    Explanation: The longest uncommon subsequences are "aaa" and "bbb".

Example 3:

    Input: a = "aaa", b = "aaa"
    Output: -1
    Explanation: Every subsequence of string a is also a subsequence of string b. Similarly, every
        subsequence of string b is also a subsequence of string a. So the answer would be -1.

Constraints:
    - 1 <= a.length, b.length <= 100
    - a and b consist of lower-case English letters.

A
    are "abcfff" and "xyzfff" considered uncommon?
        yes
    a and b always the same size?
        no
    can a and/or b be empty?
        no
    both a and b are size 1
        return 1 if a != b else 0
    a but not b or b not a:
        return a
        or
        return b

D:
    a = "hhhabciii", b = "hhhxyziii"
    a = "hhhabciii", b = "hhhabciik"
    a == b? no

P:

    return -1 if a==b else len(a)


O:
    O(n), O(1)

T:
    ("aba", "cdc"), 3
    ("aaa", "bbb"), 3
    ("aaa", "aaa"), -1
    ("hhhabciii", "hhhxyziii"), 9
    ("hhhabciii", "hhhabciik"), 9
    ("a", "b"), 1
    ("a", "a"), -1
"""


class Solution:
    def findLUSlength(self, a: str, b: str) -> int:
        return -1 if a == b else max(len(a),len(b))


cases = [
    (("aba", "cdc"), 3),
    (("aaa", "bbb"), 3),
    (("aaa", "aaa"), -1),
    (("hhhabciii", "hhhxyziii"), 9),
    (("hhhabciii", "hhhabciik"), 9),
    (("a", "b"), 1),
    (("a", "a"), -1),
]

sol = Solution()
for case, exp in cases:
    assert (
        got := sol.findLUSlength(*case)
    ) == exp, f"Failed case({case}) - expecting ({exp}), got ({got})."

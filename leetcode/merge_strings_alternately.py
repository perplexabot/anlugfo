"""
You are given two strings word1 and word2. Merge the strings by adding letters in alternating order,
    starting with word1. If a string is longer than the other, append the additional letters onto
    the end of the merged string.

Return the merged string.

Example 1:
    Input: word1 = "abc", word2 = "pqr"
    Output: "apbqcr"
    Explanation: The merged string will be merged as so:
    word1:  a   b   c
    word2:    p   q   r
    merged: a p b q c r

Example 2:
    Input: word1 = "ab", word2 = "pqrs"
    Output: "apbqrs"
    Explanation: Notice that as word2 is longer, "rs" is appended to the end.
    word1:  a   b
    word2:    p   q   r   s
    merged: a p b q   r   s

Example 3:
    Input: word1 = "abcd", word2 = "pq"
    Output: "apbqcd"
    Explanation: Notice that as word1 is longer, "cd" is appended to the end.
    word1:  a   b   c   d
    word2:    p   q
    merged: a p b q c   d

Constraints:
    - 1 <= word1.length, word2.length <= 100
    - word1 and word2 consist of lowercase English letters.

A:
    empty string?
        no
    different lengths?
        yes

D:
    aaa bbbb
    abababb

P:
    final = []
    for i in in range(min(len(a),len(b)):
        final.extend([a[i],b[i]])
    if len(a) > i:
        final.extend(a[i:])
    if len(b) > i:
        final.extend(b[i:])

O:
    time: O(m) where m is max(len(a),len(b)) or the longest a string can b
    spac: O(n1+n2) where n1 and n2 are size of strings word1 and word2

T:
    ("abc", "pqr"), "apbqcr"
    ("ab", "pqrs"), "apbqrs"
    ("abcd", "pq"), "apbqcd"
    ("aaa", "bbbb"), "abababb"
    ("a", "b"), "ab"
    ("b", "a"), "ba"
"""


class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        final = []
        l1 = len(word1)
        l2 = len(word2)
        for i in range(min(l1, l2)):
            final.extend([word1[i], word2[i]])
        if l1 > i + 1:
            final.extend(word1[i + 1 :])
        if l2 > i + 1:
            final.extend(word2[i + 1 :])
        return ''.join(final)


cases = [
    (("abc", "pqr"), "apbqcr"),
    (("ab", "pqrs"), "apbqrs"),
    (("abcd", "pq"), "apbqcd"),
    (("aaa", "bbbb"), "abababb"),
    (("a", "b"), "ab"),
    (("b", "a"), "ba"),
]

sol = Solution()
for case, exp in cases:
    assert (
        got := sol.mergeAlternately(*case)
    ) == exp, f"Failed case ({case}) - expecting ({exp}), got ({got})."

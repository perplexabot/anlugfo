"""
You are given a string s consisting of lowercase English letters, and an integer k. Your task is to
    convert the string into an integer by a special process, and then transform it by summing its
    digits repeatedly k times. More specifically, perform the following steps:

    Convert s into an integer by replacing each letter with its position in the alphabet (i.e.
        replace 'a' with 1, 'b' with 2, ..., 'z' with 26).
    Transform the integer by replacing it with the sum of its digits.
    Repeat the transform operation (step 2) k times in total.

For example, if s = "zbax" and k = 2, then the resulting integer would be 8 by the following
    operations:
        - Convert: "zbax" ➝ "(26)(2)(1)(24)" ➝ "262124" ➝ 262124
        - Transform #1: 262124 ➝ 2 + 6 + 2 + 1 + 2 + 4 ➝ 17
        - Transform #2: 17 ➝ 1 + 7 ➝ 8

Return the resulting integer after performing the operations described above.

Example 1:
    Input: s = "iiii", k = 1
    Output: 36
    Explanation:
        The operations are as follows:
        - Convert: "iiii" ➝ "(9)(9)(9)(9)" ➝ "9999" ➝ 9999
        - Transform #1: 9999 ➝ 9 + 9 + 9 + 9 ➝ 36
        Thus the resulting integer is 36.

Example 2:
    Input: s = "leetcode", k = 2
    Output: 6
    Explanation:
        The operations are as follows:
        - Convert: "leetcode" ➝ "(12)(5)(5)(20)(3)(15)(4)(5)" ➝ "12552031545" ➝ 12552031545
        - Transform #1: 12552031545 ➝ 1 + 2 + 5 + 5 + 2 + 0 + 3 + 1 + 5 + 4 + 5 ➝ 33
        - Transform #2: 33 ➝ 3 + 3 ➝ 6
        Thus the resulting integer is 6.

Example 3:
    Input: s = "zbax", k = 2
    Output: 8

Constraints:
    - 1 <= s.length <= 100
    - 1 <= k <= 10
    - s consists of lowercase English letters.

A:
    empty string
        no
    case sensitvie
        all lower
    k < 1?
        no
    repeat char
        who cares
    k large enough, end up operating on int with 1 digit?
        possible, just return that digit, try to break loop?

D:
    Input: s = "leetcode", k = 2
    12-5-5-20-3-15-4-5 = 12552031545
    k = 1
        1+2+5+5+2+0+3+1+5+4+5 = 33
    k = 2
        3+3 = 6

P:
    old = convert str to int
    curr = 0
    for i in range(k):
        old = curr
        while (old)
            d = old % 10
            old //= 10
            curr += d
        if curr < 10:
            break

O
    n is size of string s
    time: O(n) + O(k*m), where m is 2*n (since each string may at most be transformed to a int of two digits (if each char is 10th or after letter in the alphabet)
        = O(n) + O(2kn)
        = O(n) + O(kn)
        = O(kn)
    spac: O(n)


T
    "iiii", 1, 36
    "leetcode", 2, 6
    "a", 1, 1
    "a", 6, 1
    "b", 1, 2
    "b", 100, 2
    "ab", 1, 3
    "ab", 100, 3
"""


class Solution:
    def getLucky(self, s: str, k: int) -> int:
        old = int(''.join([str(ord(x) - ord('a') + 1) for x in s]))
        new = 0
        for i in range(k):
            new = 0
            while old:
                d = old % 10
                old //= 10
                new += d
            if new < 10:
                break
            old = new
        return new


cases = [
    (("iiii", 1), 36),
    (("leetcode", 2), 6),
    (("a", 1), 1),
    (("a", 6), 1),
    (("b", 1), 2),
    (("b", 100), 2),
    (("ab", 1), 3),
    (("ab", 100), 3),
]

sol = Solution()
for case, expected in cases:
    assert (
        got := sol.getLucky(*case)
    ) == expected, f"Failed case ({case})! Expecting ({expected}), got ({got})."

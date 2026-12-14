"""
You are given an integer n.

The Fibonacci sequence starts with 0 and 1, and each subsequent number is the sum of the previous
    two numbers. Its first few terms are 0, 1, 1, 2, 3, 5, 8, 13, ....

Return true if n can be expressed as the sum of three consecutive terms in the Fibonacci sequence,
    and false otherwise.

Example 1:
    Input: n = 16
    Output: true
    Explanation:
        The three consecutive terms 3, 5, and 8 have a sum of 3 + 5 + 8 = 16.

Example 2:
    Input: n = 8
    Output: false
    Explanation:
        Although 1 + 2 + 5 = 8, these terms are not consecutive in the Fibonacci sequence. No three
        consecutive terms have a sum of 8.

Example 3:
    Input: n = 2
    Output: true
    Explanation:
        The first three terms have a sum of 0 + 1 + 1 = 2.

Constraints:
    - 1 <= n <= 109

A:
    n = 0
        no
    n = 1
        yes, return false
    n = 2
        yes, true, smallest true
    negatives
        no

D:

    0 1 1 2 3 5  8
        2 4 6 10 16
                 yes (3,5,8)

P:
    ind = 2
    p0 = 0
    p1 = 1
    p2 = 1
    while true
        if p0+p1+p2 == n:
            return True
        if p0+p1+p2 > n:
            return False

        t = p2 + p1
        p0 = p1
        p1 = p2
        p2 = t

O:
    time ~ O(n)
    spac   O(1)


T:
    16 True
    10 True
    8 False
    7 False
    6 True
    5 False
    4 True
    3 False
    2 True
"""


class Solution:
    def threeFibonacciSum(self, n: int) -> bool:
        p0 = 0
        p1 = 1
        p2 = 1
        while True:
            s = sum([p0, p1, p2])
            if s == n:
                return True
            if s > n:
                return False
            t = p2 + p1
            p0 = p1
            p1 = p2
            p2 = t


cases = [
    (16, True),
    (10, True),
    (8, False),
    (7, False),
    (6, True),
    (5, False),
    (4, True),
    (3, False),
    (2, True),
]

sol = Solution()
for case, exp in cases:
    assert (
        got := sol.threeFibonacciSum(case)
    ) == exp, F"Failed case ({case}) - expecting ({exp}), got ({got})."



"""
The Fibonacci numbers, commonly denoted F(n) form a sequence, called the Fibonacci sequence, such
    that each number is the sum of the two preceding ones, starting from 0 and 1. That is,

    F(0) = 0, F(1) = 1
    F(n) = F(n - 1) + F(n - 2), for n > 1.
Given n, calculate F(n).


Example 1:
    Input: n = 2
    Output: 1
    Explanation: F(2) = F(1) + F(0) = 1 + 0 = 1.

Example 2:
    Input: n = 3
    Output: 2
    Explanation: F(3) = F(2) + F(1) = 1 + 1 = 2.

Example 3:
    Input: n = 4
    Output: 3
    Explanation: F(4) = F(3) + F(2) = 2 + 1 = 3.

Constraints:
    - 0 <= n <= 30

A:
    F(0) = ?, possible to ask?
        yes, 0
    F(1) = ?, possible to ask?
        yes, 1
    negatives?
        no
    none integers?
        no

D:
    n = 4
    index 0 1 2 3 4
          0 1 1 2 3
    n = 4 but it's actually the 5th element in the sequence

P:
    if n == 0: return 0
    if n == 1: return 1

    p0 = 0
    p1 = 1
    for (int i = 2; i <= n; i++) {
        curr = p0 + p1
        p0 = p1
        p1 = curr
    }
    return curr

O:
    time: O(n)
    spac: O(1)

T:
    2, 1
    3, 2
    4, 3
    0, 0
    1, 1
    10, 55
    9, 34
"""


class Solution:
    def fib(self, n: int) -> int:
        if n == 0:
            return 0
        if n == 1:
            return 1

        p0 = 0
        p1 = 1
        for i in range(2, n + 1):
            curr = p0 + p1
            p0 = p1
            p1 = curr
        return curr


cases = [
    (2, 1),
    (3, 2),
    (4, 3),
    (0, 0),
    (1, 1),
    (10, 55),
    (9, 34),
]

sol = Solution()
for case, expected in cases:
    assert (
        got := sol.fib(case)
    ) == expected, f"Failed case ({case}) - expecting ({expected}), got ({got})."

"""
You are given a positive integer n.

Return the maximum product of any two digits in n.

Note: You may use the same digit twice if it appears more than once in n.

Example 1:
    Input: n = 31
    Output: 3
    Explanation:
        - The digits of n are [3, 1].
        - The possible products of any two digits are: 3 * 1 = 3.
        - The maximum product is 3.

Example 2:
    Input: n = 22
    Output: 4
    Explanation:
        - The digits of n are [2, 2].
        - The possible products of any two digits are: 2 * 2 = 4.
        - The maximum product is 4.

Example 3:
    Input: n = 124
    Output: 8
    Explanation:
        - The digits of n are [1, 2, 4].
        - The possible products of any two digits are: 1 * 2 = 2, 1 * 4 = 4, 2 * 4 = 8.
        - The maximum product is 8.

Constraints:
    - 10 <= n <= 10**9

A:
    n = 0
        no, n > 10
    negative n
        no, n > 10

D:
    124
     return 4*2

P:
    m0 = 0
    m1 = 0
    while(n):
        d = n % 10
        n //= 10
        if d > m0
            m0 = d
        else if d > m1
            m1 = d
    return m0 * m1

O:
    time: O(logn)
    spac: O(1)

T:
    31, 3
    22, 4
    124, 8
    11, 1
    991, 91
    919, 91
    199, 91
    111, 1
    121, 2
    211, 2
    112, 2
"""


class Solution:
    def maxProduct(self, n: int) -> int:
        m0 = 0
        m1 = 0
        while n:
            d = n % 10
            n //= 10
            if m0 <= m1 and d > m0:
                m0 = d
            elif m1 < m0 and d > m1:
                m1 = d
        return m0 * m1


cases = [
    (31, 3),
    (22, 4),
    (124, 8),
    (11, 1),
    (991, 81),
    (919, 81),
    (199, 81),
    (111, 1),
    (121, 2),
    (211, 2),
    (112, 2),
]

sol = Solution()

for case, exp in cases:
    assert (
        got := sol.maxProduct(case)
    ) == exp, f"Failed case ({case}), got ({got}), expecting ({exp})."

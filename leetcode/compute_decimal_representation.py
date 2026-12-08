"""
You are given a positive integer n.

A positive integer is a base-10 component if it is the product of a single digit from 1 to 9 and a
    non-negative power of 10. For example, 500, 30, and 7 are base-10 components, while 537, 102,
    and 11 are not.

Express n as a sum of only base-10 components, using the fewest base-10 components possible.
Return an array containing these base-10 components in descending order.

Example 1:
    Input: n = 537
    Output: [500,30,7]
    Explanation:
    We can express 537 as 500 + 30 + 7. It is impossible to express 537 as a sum using fewer than 3
        base-10 components.

Example 2:
    Input: n = 102
    Output: [100,2]
    Explanation:
    We can express 102 as 100 + 2. 102 is not a base-10 component, which means 2 base-10 components
        are needed.

Example 3:
    Input: n = 6
    Output: [6]
    Explanation:
        6 is a base-10 component.

Constraints:
    - 1 <= n <= 10**9

A:
    isn't something always a project of a non-negative power of 10?
        yes, all numbers are always divisble by 10**0
    can a sum of base-10 components be a single base-10 component?
        yes?
    what if n = 1?
        10**0 * 1, it is a base10 comp, just return 1
    if n <= 10
        it is a base10 component, return n
    if n > 10
        e.g 11
            we know closest base10 component is 10, so 10 and a digit would be
                10 and 1
        we can see that a base10 component can always be found at i*10 for i = {1,2,3...}
            and we can reach any number by doing (i*10) + (n-(i*10), where i*10 is the maximum below
            or equal to n
        the question is can another base10 be found with in i*10 and (i*10 + 9) that is closer to n?
            we can run a search between i*10 and (i+1)*10 for any other base10 components
        can we prove that base10 components only exist at i*10 for i={1,2,3...}
            yes any number between i*10 and (i+1)*10 is not a base10 component because none make % 10 == 0
D:
    n = 16464
    ints = [4]

    n = 16460
    ints = [4,60,400,6000,10000]

    ----

    n = 104


P:
    nums = [n%10]
    n //= 10

    tens = 1
    while (n)
        nums.append(n%10 * 10**tens)
        n //= 10
    return tens

O:
    time: O(logn)
    spac: O(1)

T:
    (537 [500,30,7]),
    (102 [100,2]),
    (6 [6]),
    (16464 [4,60,400,6000,10000]),
"""

from typing import List


class Solution:
    def decimalRepresentation(self, n: int) -> List[int]:
        if n < 11:
            return [n]

        nums = [] if n % 10 == 0 else [n % 10]
        n //= 10
        tens = 1
        while n:
            if n % 10:
                nums.append((n % 10) * (10**tens))
            n //= 10
            tens += 1
        return nums[::-1]


cases = [
    (537, [500, 30, 7]),
        (102, [100, 2]),
        (6, [6]),
        (16464, [10000, 6000, 400, 60, 4]),
]

sol = Solution()
for n, exp in cases:
    assert (
        got := sol.decimalRepresentation(n)
    ) == exp, f"Failed case ({n}) - expecting ({exp}), got ({got})."

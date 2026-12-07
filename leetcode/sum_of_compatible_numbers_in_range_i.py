"""You are given two integers n and k.
A positive integer x is called compatible if it satisfies both of the following conditions:
    - abs(n - x) <= k
    - (n & x) == 0
Return the sum of all compatible integers x.
Note:
    - Here, & denotes the bitwise AND operator.
    - The absolute difference between integers i and j is defined as abs(i - j).

Example 1:
    Input: n = 2, k = 3
    Output: 10
    Explanation:
        The compatible integers are:
            x = 1, since abs(2 - 1) = 1 and 2 & 1 = 0.
            x = 4, since abs(2 - 4) = 2 and 2 & 4 = 0.
            x = 5, since abs(2 - 5) = 3 and 2 & 5 = 0.
        Thus, the answer is 1 + 4 + 5 = 10.

Example 2:
    Input: n = 5, k = 1
    Output: 0
    Explanation:
        There are no compatible integers in the range [4, 6]. Thus, the answer is 0.

Constraints:
    - 1 <= n <= 100
    - 1 <= k <= 100

A
    n > k?
    k > n?
    n == k?
    can x be 0
        no
    can x be negative
        no
    can k be 0 or less?
        no
    can n be 0 or less
        no
    what happens if x = n?
        passes first condition but fails second, so x = n is never compatible

D
    Input: n = 2, k = 3
    sum = 0
    x = 1
        2-1 <= 3? yes
        2&1 == 0? yes
        sum += 1
    x = 2
        2-2 <= 3> yes
        2&2 == 0? no
    x = 3
        abs(2-3) <= 3? yes
        2&3 == 0? no
    x = 4
        abs(2-4) <= 3? yes
        2&4 == 0? yes
        sum += 4
    x = 5
        abs(2-5) <= 3? yes
        2&5 == 0? yes
        sum += 5
    x = 6
        abs(2-6) <= 3? no
        kill
    return 1 + 4 + 5 = 10

    Input: n = 1, k = 1
    sum = 0
    x = 1
        abs(1-1) <= 1? yes
        1&1 == 0? no
    x = 2
        abs(1-2) <= 1? yes
        2&1 == 0? yes
        sum += 2
    x = 3
        abs(1-3) <= 1 no
        kill
    return 2

    Input: n = 2, k = 1
    sum = 0
    x = 1
        abs(2-1) <= 1? yes
        1&2 == 0? yes
        sum += 1
    x = 2
        abs(2-2) <= 1 yes
        2&2 == 0? no
    x = 3
        abs(2-3) <= 1 yes
        3&2 == 0? no
    x = 4
        abs(2-4) <= 1 no
        kill
    return 1

    Input: n = 3, k = 1
    sum = 0
    x_start = max(1, n-k) = 2
    x_end = n+k = 4
    x = 2
        abs(n-2) = 1 <= 1? yes
        n&x == 0? no
    x = 3
        abs(n-3) = 0 <= 1? yes
        n&x == 0? no
    x = 4
        abs(n-4) = 1 <= 1? yes
        n&x == 0? yes
        sum += 4
    return 4

    Input: n = 4, k = 1
    sum = 0
    x_start = max(1, n-k) = 3
    x_end = n+k = 5
    x = 3
        abs(n-3) = 1 <= 1? yes
        n&x == 0? yes
        sum += 3
    x = 4
        abs(n-4) = 0 <= 1? yes
        n&x == 0? no
    x = 5
        abs(n-5) = 1 <= 1? yes
        n&x == 0? no
        sum += 4
    return 3

P
    abs(n-x) = n-x <= k AND -(n-x) <= k
    => x >= n-k AND x <= k+n
    since n - k can be negative but x needs to be positive:
    x_start = max(1, n-k)

    sum = 0
    x = max(1,n-k)
    while x < n+k:
        if (n&x == 0):
            sum+=x
    return sum

O:
    time:   O(k+n)
    spac:   O(1)

T:
    n  k  expected
    2, 3, 10
    5, 1, 0
    1, 1, 1
    2, 1, 1
    3, 1, 0
    4, 1, 0
"""


class Solution:
    def sumOfGoodIntegers(self, n: int, k: int) -> int:
        s = 0
        x = max(1, n - k)
        while x <= k + n:
            if n & x == 0:
                s += x
            x += 1
        return s


cases = [
    ((2, 3), 10),
    ((5, 1), 0),
    ((1, 1), 2),
    ((2, 1), 1),
    ((3, 1), 4),
    ((4, 1), 3),
    ((6, 2), 8),
]

sol = Solution()
for case, expected in cases:
    assert (
        got := sol.sumOfGoodIntegers(*case)
    ) == expected, f"Failed case ({case}) - expecting ({expected}), got ({got})."

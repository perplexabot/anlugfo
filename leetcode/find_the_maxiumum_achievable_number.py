"""
Given two integers, num and t. A number x is achievable if it can become equal to
    num after applying the following operation at most t times:
        - Increase or decrease x by 1, and simultaneously increase or decrease num by 1.

Return the maximum possible value of x.

Example 1:
    Input: num = 4, t = 1
    Output: 6
    Explanation:
        Apply the following operation once to make the maximum achievable number equal to num:
            Decrease the maximum achievable number by 1, and increase num by 1.

Example 2:
    Input: num = 3, t = 2
    Output: 7
    Explanation:
        Apply the following operation twice to make the maximum achievable number equal to num:
            Decrease the maximum achievable number by 1, and increase num by 1.

Constraints:
    - 1 <= num, t <= 50

A:
    can t be 0?
        no, x = num
    negatives?
        no
    can x be negative?
        yes, but can be chosen to be positive if num is always positive

D:
    Input: num = 3, t = 2
       num + t = x - t
    => x = num + 2t


    Input: num = 1, t = 5
    x = 11

P:
    return num + 2t

O:
    O(1)

T:
    4, 1, 6
    3, 2, 7
    1, 0, 1
    1, 5, 11
"""


class Solution:
    def theMaximumAchievableX(self, num: int, t: int) -> int:
        return num + (2 * t)


cases = [
    ((4, 1), 6),
    ((3, 2), 7),
    ((1, 0), 1),
    ((1, 5), 11),
]

sol = Solution()

for case, expected in cases:
    assert (
        got := sol.theMaximumAchievableX(*case)
    ) == expected, f"Failed case ({case}) - expecting({expected}), got ({got})."

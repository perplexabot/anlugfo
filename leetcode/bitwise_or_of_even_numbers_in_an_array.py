"""
You are given an integer array nums.
Return the bitwise OR of all even numbers in the array.
If there are no even numbers in nums, return 0.

Example 1:
    Input: nums = [1,2,3,4,5,6]
    Output: 6
    Explanation:
        The even numbers are 2, 4, and 6. Their bitwise OR equals 6.

Example 2:
    Input: nums = [7,9,11]
    Output: 0
    Explanation:
        There are no even numbers, so the result is 0.

Example 3:
    Input: nums = [1,8,16]
    Output: 24
    Explanation:
        The even numbers are 8 and 16. Their bitwise OR equals 24.

Constraints:
    - 1 <= nums.length <= 100
    - 1 <= nums[i] <= 100

A:
    empty nums
        no
    size 1
        solve
    negatives
        no

D:
    Input: nums = [1,8,16]
    1
    8   t |= 8
    16  t |= 16
    return 24

P:
    t = 0
    for i in nums:
        if nums % 2 == 0
            t |= i
    return t

O:
    O(n), O(1)

T:
    [1,2,3,4,5,6],6
    [7,9,11], 0
    [1,8,16], 24
    [1], 0
    [2], 2
    [1,2], 2
    [2,2], 2
    [2,1], 2
"""

from typing import List


class Solution:
    def evenNumberBitwiseORs(self, nums: List[int]) -> int:
        t = 0
        for n in nums:
            if n % 2 == 0:
                t |= n
        return t


cases = [
    ([1, 2, 3, 4, 5, 6], 6),
    ([7, 9, 11], 0),
    ([1, 8, 16], 24),
    ([1], 0),
    ([2], 2),
    ([1, 2], 2),
    ([2, 2], 2),
    ([2, 1], 2),
]

sol = Solution()
for case, exp in cases:
    assert (
        got := sol.evenNumberBitwiseORs(case)
    ) == exp, f"Failed case ({case}) - expecting ({exp}), got ({got})."

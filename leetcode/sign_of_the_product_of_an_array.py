"""
Implement a function signFunc(x) that returns:
    - 1 if x is positive.
    - -1 if x is negative.
    - 0 if x is equal to 0.

You are given an integer array nums. Let product be the product of all values in the array nums.

Return signFunc(product).

Example 1:
    Input: nums = [-1,-2,-3,-4,3,2,1]
    Output: 1
    Explanation: The product of all values in the array is 144, and signFunc(144) = 1

Example 2:
    Input: nums = [1,5,0,2,-3]
    Output: 0
    Explanation: The product of all values in the array is 0, and signFunc(0) = 0

Example 3:
    Input: nums = [-1,1,-1,1,-1]
    Output: -1
    Explanation: The product of all values in the array is -1, and signFunc(-1) = -1

Constraints:
    - 1 <= nums.length <= 1000
    - -100 <= nums[i] <= 100

A:
    empty arr:
        no
    arr of size 1
        solve
    non ints
        no

D:
        ms
    -1  1
    -2  2
    -3  3
    -4  4
    3   4
    2   4
    1   4

    ms % 2 == 0 return 1 else -1

P:
    ms = 0
    for i in arrs:
        if not i:
            return 0
        if i < 0
            ms++
    return 1 if ms % 2 == 0 else -1

O:
    O(n), O(1)

T:
    [-1,-2,-3,-4,3,2,1], 1
    [1,5,0,2,-3], 0
    [-1,1,-1,1,-1], -1
    [-1], -1
    [0], 0
    [1], 1
"""


class Solution:
    def arraySign(self, nums: list[int]) -> int:
        ms = 0
        for i in nums:
            if not i:
                return 0
            if i < 0:
                ms += 1
        return -1 if ms % 2 else 1


cases = [
    ([-1, -2, -3, -4, 3, 2, 1], 1),
    ([1, 5, 0, 2, -3], 0),
    ([-1, 1, -1, 1, -1], -1),
    ([-1], -1),
    ([0], 0),
    ([1], 1),
]

sol = Solution()
for n, exp in cases:
    assert (got := sol.arraySign(n)) == exp, f"Failed case ({n}) - expecting ({exp}), got ({got})."

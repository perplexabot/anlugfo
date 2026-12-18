"""
Given an array nums of n integers and an integer k, determine whether there exist two adjacent of
    length k such that both subarrays are strictly increasing. Specifically, check if there are two
    subarrays starting at indices a and b (a < b), where:

    - Both subarrays nums[a..a + k - 1] and nums[b..b + k - 1] are strictly increasing.
    - The subarrays must be adjacent, meaning b = a + k.

Return true if it is possible to find two such subarrays, and false otherwise.

Example 1:
    Input: nums = [2,5,7,8,9,2,3,4,3,1], k = 3
    Output: true
    Explanation:
        The subarray starting at index 2 is [7, 8, 9], which is strictly increasing.
        The subarray starting at index 5 is [2, 3, 4], which is also strictly increasing.
        These two subarrays are adjacent, so the result is true.

Example 2:
    Input: nums = [1,2,3,4,4,4,4,5,6,7], k = 5
    Output: false

Constraints:
    - 2 <= nums.length <= 100
    - 1 < 2 * k <= nums.length
    - -1000 <= nums[i] <= 1000

A:
    k = 0?
        no
    why is between 1/2 < k < len/2?
        since at most it'll be half the arr
    empty arr:
        no
    arr size of one
        no
    k = 1
        yes
    can the arrays overlap
        no, adjacent

D:
    Input: nums = [2,5,7,8,9,2,3,4,3,1], k = 3
    2 5 7 8 9, rolling_cnt = 1
    2 3 4, rolling_cnt = 2, return true
    3
    1

P:
    curr = 1
    roll = 0

    if k == 1:
        return true

    last = False
    for i in 1..len(nums)
        if arr[i-1] < arr[i]
            curr++
        else:
            if curr >= k*2:
                return true
            if curr >= k:
                if last = True:
                    return True
                last = True
                roll++
            else:
                last = False
            curr = 0

O:
    O(n)
    O(1)

T:
    [2,5,7,8,9,2,3,4,3,1], 3, True
    [1,2,3,4,4,4,4,5,6,7], 5, False
    [1,2,3,4], 2, True
    [1,1,3,4], 2, False
    [1,1,2,3,4], 2, True
    [1,2,2,3,4], 2, True
    [1,2,3,4,4], 2, True
    [1,2,3,4], 2, True
"""

from typing import List


class Solution:
    def hasIncreasingSubarrays(self, nums: List[int], k: int) -> bool:
        curr = 1

        if k == 1:
            return True

        last = False
        for i in range(1, len(nums)):
            if nums[i - 1] < nums[i]:
                curr += 1
            else:
                if curr >= k * 2:
                    return True
                if curr >= k:
                    if last:
                        return True
                    last = True
                else:
                    last = False
                curr = 1
        return True if curr >= k * 2 or (curr >= k and last) else False


cases = [
    ([2, 5, 7, 8, 9, 2, 3, 4, 3, 1], 3, True),
    ([1, 2, 3, 4, 4, 4, 4, 5, 6, 7], 5, False),
    ([1, 2, 3, 4], 2, True),
    ([1, 1, 3, 4], 2, False),
    ([1, 1, 2, 3, 4], 2, True),
    ([1, 2, 2, 3, 4], 2, True),
    ([1, 2, 3, 4, 4], 2, True),
    ([1, 2, 3, 4], 2, True),
]

sol = Solution()
for (*case, exp) in cases:
    assert (
        got := sol.hasIncreasingSubarrays(*case)
    ) == exp, f"Failed case ({case}) - expecting ({exp}), got ({got})."

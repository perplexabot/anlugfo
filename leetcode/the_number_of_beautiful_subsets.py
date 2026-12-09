"""
You are given an array nums of positive integers and a positive integer k.

A subset of nums is beautiful if it does not contain two integers with an absolute difference equal
    to k.

Return the number of non-empty beautiful subsets of the array nums.

A subset of nums is an array that can be obtained by deleting some (possibly none) elements from nums.
Two subsets are different if and only if the chosen indices to delete are different.

Example 1:
    Input: nums = [2,4,6], k = 2
    Output: 4
    Explanation: The beautiful subsets of the array nums are: [2], [4], [6], [2, 6].
    It can be proved that there are only 4 beautiful subsets in the array [2,4,6].

Example 2:
    Input: nums = [1], k = 1
    Output: 1
    Explanation: The beautiful subset of the array nums is [1].
    It can be proved that there is only 1 beautiful subset in the array [1].

Constraints:
    - 1 <= nums.length <= 18
    - 1 <= nums[i], k <= 1000

A
    nums is empty
        no
    nums is positives
        ye
    k=0?
        no
    same num in nums?
        possible
    all the same num?
        possible but will always return 0 no matter k
    can a beautiful set be size of 1 or 0?
        yes on size 1, no on size 0

D:
    Input: nums = [2,4,6], k = 2
    2
    4
    6
    2,6
    return 4

O:
    worst case, T(N) = O(1) where N = len(nums)
        T(n)                                                        = 1O(1) + 2T(n+1)
             = 1O(1) + 2(O(1) + 2T(n+2))                            = 3O(1) + 4T(n+2)
             = 3O(1) + 4(O(1) + 2T(n+3))                            = 7O(1) + 8T(n+3)
                                                                    = ((2**k)-1)O(1) + (2**k)T(n+k)
        T(N) = ((2**k)-1)O(1) + (2**k)T(N), so N=n+k => k = N-n
        T(n) = ((2**(N-n))+1)O(1) + (2**(N-n))T(n)

"""

from typing import List


class Solution:
    def beautifulSubsets(self, nums: List[int], k: int) -> int:
        total = 0

        def bt(d, nums, currSet):
            nonlocal total
            if d == len(nums):
                return

            if all(abs(x - nums[d]) != k for x in currSet):
                currSet.append(nums[d])
                bt(d + 1, nums, currSet)

                total += 1
                currSet.pop()
            bt(d + 1, nums, currSet)

        cset = []
        bt(0, nums, cset)
        return total


sol = Solution()

a = sol.beautifulSubsets([2, 4, 6], 2)

print(a)

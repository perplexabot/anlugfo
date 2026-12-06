"""
You are given two integer arrays nums1 and nums2 of sizes n and m, respectively. Calculate the
    following values:
        - answer1 : the number of indices i such that nums1[i] exists in nums2.
        - answer2 : the number of indices i such that nums2[i] exists in nums1.
Return [answer1,answer2].

Example 1:
    Input: nums1 = [2,3,2], nums2 = [1,2]
    Output: [2,1]
Example 2:
    Input: nums1 = [4,3,2,3,1], nums2 = [2,2,5,2,3,6]
    Output: [3,4]
    Explanation:
        The elements at indices 1, 2, and 3 in nums1 exist in nums2 as well. So answer1 is 3.
        The elements at indices 0, 1, 3, and 4 in nums2 exist in nums1. So answer2 is 4.
Example 3:
    Input: nums1 = [3,4,2,3], nums2 = [1,5]
    Output: [0,0]
    Explanation:
        No numbers are common between nums1 and nums2, so answer is [0,0].

Constraints:
    - n == nums1.length
    - m == nums2.length
    - 1 <= n, m <= 100
    - 1 <= nums1[i], nums2[i] <= 100

A:
    can n/m be 0?
        no
    if n or m is zero
        check once
    repeats?
        yes

D:
    Input: nums1 = [2,3,2], nums2 = [1,2]
    s1 = {2,3} s2 = {1,2}
    for nums1
        2 in s2? yes
        3 in s2? no
        2 in s3? yes
        ans1  =  2
    for nums2
        1 in s1? no
        2 in s1? yes
        ans2  =  1
    return 2,1

P:
    s1 = set(nums1), s2 = set(nums2)
    for n in numsi:
        if n in s2:
            ans1++
    for n in nums2:
        if n in s1:
            ans2++

O:
    above algo:
        time: O(n+m)
        spac: O(n+m)

    might also be able to sort first then iterate both
        time: O(nlogn) + O(mlogm) + O(max(n,m))
        spac: O(1)

T:
    [2,3,2], [1,2], [2,1]
    [4,3,2,3,1], [2,2,5,2,3,6], [3,4]
    [3,4,2,3], [1,5], [0,0]
    [1],[1], [1,1]
    [2],[1], [0,0]
    [1,1],[1], [2,1]
    [1],[1,1], [1,2]
"""


class Solution:
    def findIntersectionValues(self, nums1: List[int], nums2: List[int]) -> List[int]:
        s1 = set(nums1)
        s2 = set(nums2)

        answer1 = 0
        answer2 = 0
        for n in nums1:
            if n in s2:
                answer1 += 1
        for n in nums2:
            if n in s1:
                answer2 += 1
        return [answer1, answer2]


sol = Solution()

cases = [
    (([2, 3, 2], [1, 2]), [2, 1]),
    (([4, 3, 2, 3, 1], [2, 2, 5, 2, 3, 6]), [3, 4]),
    (([3, 4, 2, 3], [1, 5]), [0, 0]),
    (([1], [1]), [1, 1]),
    (([2], [1]), [0, 0]),
    (([1, 1], [1]), [2, 1]),
    (([1], [1, 1]), [1, 2]),
]

for nums, expected in cases:
    assert (
        got := sol.findIntersectionValues(*nums)
    ) == expected, f"Failed case ({nums}) - expecting ({expected}), got ({got})."

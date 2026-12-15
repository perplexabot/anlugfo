"""
Given an array of integers arr, and three integers a, b and c. You need to find the number of good
    triplets.

A triplet (arr[i], arr[j], arr[k]) is good if the following conditions are true:
    - 0 <= i < j < k < arr.length
    - |arr[i] - arr[j]| <= a
    - |arr[j] - arr[k]| <= b
    - |arr[i] - arr[k]| <= c

Where |x| denotes the absolute value of x.

Return the number of good triplets.

Example 1:
    Input: arr = [3,0,1,1,9,7], a = 7, b = 2, c = 3
    Output: 4
    Explanation: There are 4 good triplets: [(3,0,1), (3,0,1), (3,1,1), (0,1,1)].

Example 2:
    Input: arr = [1,1,2,2,3], a = 0, b = 0, c = 1
    Output: 0
    Explanation: No triplet satisfies all conditions.

Constraints:
    - 3 <= arr.length <= 100
    - 0 <= arr[i] <= 1000
    - 0 <= a, b, c <= 1000

A:
    len(arr) < 3:
        no
    repeatS?
        yes
    a == b == c?
        ?

D:
                  0 1 2 3 4
    Input: arr = [1,1,2,2,3], a = 0, b = 0, c = 1
    ways: nC3)?

P:
    cnt = 0
    for each combination of 3 :
        if good:
            cnt++


O:
    O(n!/(3!(n-3)!))

T:
    ([3,0,1,1,9,7], 7, 2, 3), 4
    ([1,1,2,2,3], 0, 0, 1), 0
    ([1,1,1],0,0,0),1
    ([1,1,1],1,0,0),0
    ([1,1,1],0,1,0),0
    ([1,1,1],0,0,1),0
    ([2,1,1],1,0,0),1
"""

from itertools import combinations


class Solution:
    def countGoodTriplets(self, arr: List[int], a: int, b: int, c: int) -> int:
        return sum(
            1
            for trip in combinations(arr, 3)
            if abs(trip[0] - trip[1]) <= a
            and abs(trip[1] - trip[2]) <= b
            and abs(trip[0] - trip[2]) <= c
        )


cases = [
    (([3, 0, 1, 1, 9, 7], 7, 2, 3), 4),
    (([1, 1, 2, 2, 3], 0, 0, 1), 0),
    (([1, 1, 1], 0, 0, 0), 1),
    (([1, 1, 1], 1, 0, 0), 1),
    (([1, 1, 1], 0, 1, 0), 1),
    (([1, 1, 1], 0, 0, 1), 1),
    (([2, 1, 1], 1, 0, 0), 0),
]

sol = Solution()
for case, exp in cases:
    assert (
        got := sol.countGoodTriplets(*case)
    ) == exp, f"Failed case ({case}) - expecting ({exp}), got ({got})."

"""
Given an integer array nums of unique elements, return all possible (the power set).

The solution set must not contain duplicate subsets. Return the solution in any order.

Example 1:
    Input: nums = [1,2,3]
    Output: [[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]]

Example 2:
    Input: nums = [0]
    Output: [[],[0]]

Constraints:
    - 1 <= nums.length <= 10
    - -10 <= nums[i] <= 10
    - All the numbers of nums are unique.

A:
    nums is empty?
        not possibe
    is the empty set part of the subset
        yes
    nums is uniques
        yes
    num of size 1:
        empty + self

D:
    nums = [1,2]
        []
        [1]
        [2]
        [1,2]

P:
    sets = []
    sethelper(question, currentSet):
        if question == len(num):
            sets.append(currentSet)

        currentSet.append(nums[question])
        sethelper(question+1, currentSet)
        currentSet.pop()

        sethelper(question+1, currentSet)

O:
    W(n) = 1
    W(t) = W(t+1) + W(t+1) + O(1)
         = 2W(t+1) + 1O(1)
         = 4W(t+2) + 3O(1)
         = 8W(t+3) + 7O(1)
    When W(n) = W(t+k), k = n - t
    W(t) = 2**(n-t)W(n) + (2**(n-t) - 1)O(1) , (W(n) = O(1))
         = O(2**(n-t))
         for t = 0, O(2**n)

T:
    ([], [[]]),
    ([1], [[],[1]]),
    ([1,2], [[],[1],[2],[1,2]])
"""


class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        sets = []

        def helper(question, currentSet):
            if question == len(nums):
                sets.append(currentSet[:])
            else:
                currentSet.append(nums[question])
                helper(question + 1, currentSet)
                currentSet.pop()

                helper(question + 1, currentSet)
        s = []
        helper(0, s)
        return sets


cases = [
    ([1, 2, 3], [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]),
    ([0], [[], [0]]),
    ([], [[]]),
    ([1], [[], [1]]),
    ([1, 2], [[], [1], [2], [1, 2]]),
]

sol = Solution()
for case, exp in cases:
    got = sol.subsets(case)

    ansS = set(frozenset(s) for s in got)
    expS = set(frozenset(s) for s in exp)

    if ansS != expS:
        print(f"Failed case ({case}) - expecting ({exp}), got ({got}).")

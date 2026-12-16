"""
You are playing the following Nim Game with your friend:

    Initially, there is a heap of stones on the table.
    You and your friend will alternate taking turns, and you go first.
    On each turn, the person whose turn it is will remove 1 to 3 stones from the heap.
    The one who removes the last stone is the winner.

Given n, the number of stones in the heap, return true if you can win the game assuming both you and
    your friend play optimally, otherwise return false.

Example 1:
    Input: n = 4
    Output: false
    Explanation: These are the possible outcomes:
    1. You remove 1 stone. Your friend removes 3 stones, including the last stone. Your friend wins.
    2. You remove 2 stones. Your friend removes 2 stones, including the last stone.
        Your friend wins.
    3. You remove 3 stones. Your friend removes the last stone. Your friend wins.
    In all outcomes, your friend wins.

Example 2:
    Input: n = 1
    Output: true

Example 3:
    Input: n = 2
    Output: true

Constraints:
    - 1 <= n <= 231 - 1

A:
D:
    3
        reduce stack and take one
    2
        reduce stack
    1
        take one

    first one to reach 3 or less wins

        n = 4
            i x n=3
            t w
        n = 5
            i 1 n=4
            t x n=3
            i w
        n = 6
            i 2 n=4
            t x n=3
            i w
        n = 7
            i 3 n=4
            t x
            i w
        n = 8
            i x n=7
            t w
        n = 9
            i 1 n=8
            i w
        n = 10
            i 2 n=8
            t x n=7
            i w
        n = 11
            i 3 n=8
            t x n=7
            i w
        n = 12
            i x n=11
            t w

P:
    return n % 4

O:
    O(1)

T:
    (1,True)
    (2,True)
    (3,True)
    (4,False)
    (5,True)
    (6,True)
    (7,True)
    (8,False)
"""


class Solution:
    def canWinNim(self, n: int) -> bool:
        return n % 4 != 0


cases = [
    (1, True),
    (2, True),
    (3, True),
    (4, False),
    (5, True),
    (6, True),
    (7, True),
    (8, False),
]

sol = Solution()
for case, exp in cases:
    assert (
        got := sol.canWinNim(case)
    ) == exp, f"Failed case ({case}) - expecting ({exp}), got ({got})."

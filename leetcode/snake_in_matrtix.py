"""
There is a snake in an n x n matrix grid and can move in four possible directions. Each cell
    in the grid is identified by the position: grid[i][j] = (i * n) + j.

The snake starts at cell 0 and follows a sequence of commands.

You are given an integer n representing the size of the grid and an array of strings commands
    where each command[i] is either "UP", "RIGHT", "DOWN", and "LEFT". It's guaranteed that
    the snake will remain within the grid boundaries throughout its movement.

Return the position of the final cell where the snake ends up after executing commands.

Example 1:
    Input: n = 2, commands = ["RIGHT","DOWN"]
    Output: 3
    Explanation:
    0	1
    2	3
    0	1
    2	3
    0	1
    2	3

Example 2:
    Input: n = 3, commands = ["DOWN","RIGHT","UP"]
    Output: 1
    Explanation:
    0	1	2
    3	4	5
    6	7	8
    0	1	2
    3	4	5
    6	7	8
    0	1	2
    3	4	5
    6	7	8
    0	1	2
    3	4	5
    6	7	8

Constraints:
    - 2 <= n <= 10
    - 1 <= commands.length <= 100
    - commands consists only of "UP", "RIGHT", "DOWN", and "LEFT".
    - The input is generated such the snake will not move outside of the boundaries.

A:
    grid of size 1x1
        no
    grid of size 2x2
        yes, solve it!
    snake is dimensionless
        yes
    anything other than rldu?
        no
    possible to have no commands?
        no
    snake never leaves bounds
        given

D:
    Input: n = 2, commands = ["RIGHT","DOWN"]
        simplified commands = ["RIGHT","DOWN"]
        starts at   0
        move down   0 + n
        move right  0 + n + 1
        = n + 1 = 3

    Input: n = 3, commands = ["DOWN","RIGHT","UP"]
        simplified commands = ["RIGHT"]
        starts at   0
        move right  0 + 1
        = 0 + 1 = 1

P:
    simplify list
    iterate list and track cell
    return cell

O:
    time:
        simplify list               :   O(n)
        iterate simplified list     :   O(n)
        => O(n)
    spac:
        simplify list               :   O(n)
        iterate simplified list     :   O(1)
        => O(n)

T:
    2, ["RIGHT","DOWN"], 3
    3, ["DOWN","RIGHT","UP"], 1
    10, ["UP", "DOWN"], 0
    10, ["DOWN"], 10
    10, ["DOWN", "UP"], 0
"""

from collections import Counter
from typing import List


class Solution:
    def finalPositionOfSnake(self, n: int, commands: List[str]) -> int:
        c = Counter(commands)
        rightleft = c['RIGHT'] - c['LEFT']
        downup = c['DOWN'] - c['UP']

        return 0 + (n * downup) + rightleft


cases = [
    ((2, ["RIGHT", "DOWN"]), 3),
    ((3, ["DOWN", "RIGHT", "UP"]), 1),
    ((10, ["UP", "DOWN"]), 0),
    ((10, ["DOWN"]), 10),
    ((10, ["DOWN", "UP"]), 0),
]

sol = Solution()
for case, expected in cases:
    assert (
        got := sol.finalPositionOfSnake(*case)
    ) == expected, f"Failed case ({case}) - expecting ({expected}), got ({got})."

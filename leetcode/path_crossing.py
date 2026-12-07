"""
Given a string path, where path[i] = 'N', 'S', 'E' or 'W', each representing moving one unit north,
    south, east, or west, respectively. You start at the origin (0, 0) on a 2D plane and walk on the
    path specified by path.

Return true if the path crosses itself at any point, that is, if at any time you are on a location
    you have previously visited. Return false otherwise.

Example 1:
    Input: path = "NES"
    Output: false
    Explanation: Notice that the path doesn't cross any point more than once.

Example 2:
    Input: path = "NESWW"
    Output: true
    Explanation: Notice that the path visits the origin twice.

Constraints:
    - 1 <= path.length <= 10**4
    - path[i] is either 'N', 'S', 'E', or 'W'.

A:
    empty paths
        no
    upper vs lower
        upper
D:
    Input: path = "NESWW"
         N E S W
    N    1 0 0 0
    E    1 1 0 0
    S    1 1 1 0
    W    1 1 1 1 ?
    W    1 1 1 2

    Input: path = "NEESW"
         N E S W
    N    1 0 0 0
    E    1 1 0 0
    E    1 2 0 0
    S    1 2 1 0
    W    1 2 1 1
P:
    curr = (0,0)
    prevs = set([curr])
    for hop in path:
        curr = get_coor(curr,hop)
        if curr in prevs:
            return true
        prevs.add(curr)
    return false

O:
    time: O(n)
    spac: O(n)
    Anyway to O(1) space?

T:
    "NES", false
    "NESWW", true
    "W", false
    "E", false
    "S", false
    "N", false
    "NS", true
    "SN", true
    "WE", true
    "EW", true
    "WW", false
    "SS", false
    "NN", false
"""


class Solution:
    def isPathCrossing(self, path: str) -> bool:
        curr = [0, 0]
        prevs = set([tuple(curr)])
        for direction in path:
            if direction == 'N':
                curr[1] += 1
            if direction == 'S':
                curr[1] -= 1
            if direction == 'E':
                curr[0] += 1
            if direction == 'W':
                curr[0] -= 1

            if tuple(curr) in prevs:
                return True

            prevs.add(tuple(curr))

        return False


cases = [
    ("NES", False),
    ("NESWW", True),
    ("W", False),
    ("E", False),
    ("S", False),
    ("N", False),
    ("NS", True),
    ("SN", True),
    ("WE", True),
    ("EW", True),
    ("WW", False),
    ("SS", False),
    ("NN", False),
]

sol = Solution()
for case, expected in cases:
    assert (
        got := sol.isPathCrossing(case)
    ) == expected, f"Failed case ({case}) - expecting ({expected}), got ({got})."

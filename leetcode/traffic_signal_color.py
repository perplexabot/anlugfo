"""
You are given an integer timer representing the remaining time (in seconds) on a traffic signal.

The signal follows these rules:
    - If timer == 0, the signal is "Green"
    - If timer == 30, the signal is "Orange"
    - If 30 < timer <= 90, the signal is "Red"

Return the current state of the signal. If none of the above conditions are met, return "Invalid".

Example 1:
    Input: timer = 60
    Output: "Red"
    Explanation:
        Since timer = 60, and 30 < timer <= 90, the answer is "Red".

Example 2:
    Input: timer = 5
    Output: "Invalid"
    Explanation:
        Since timer = 5, it does not satisfy any of the given conditions, the answer is "Invalid".

Constraints:
    - 0 <= timer <= 1000

A:
    non int?
        yes
    less than 0
        no
    0 < t < 30
        invalid
    t > 90
        invalid

D:
     45 Red

P:
    if t ==0 return G
    if t ==30 return O
    if 30 < t <= 90 return R
    return invalid

O:
    O1 O1

T:
    45 "Red"
    60 "Red"
    5 "Invalid"
    0 "Green"
    15 "Invalid"
    30 "Orange"
    31 "Red"
    90 "Red"
    91 "Invalid"
"""


class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer == 0:
            return "Green"
        if timer == 30:
            return "Orange"
        if 30 < timer <= 90:
            return "Red"
        return "Invalid"


cases = [
    (45, "Red"),
    (60, "Red"),
    (5, "Invalid"),
    (0, "Green"),
    (15, "Invalid"),
    (30, "Orange"),
    (31, "Red"),
    (90, "Red"),
    (91, "Invalid"),
]

sol = Solution()

for case, exp in cases:
    assert (
        got := sol.trafficSignal(case)
    ) == exp, f"Failed case ({case}) - expecting ({exp}), got ({got})."

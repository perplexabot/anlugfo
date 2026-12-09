"""
You are given a 0-indexed integer array batteryPercentages having length n, denoting the battery
    percentages of n 0-indexed devices.
Your task is to test each device i in order from 0 to n - 1, by performing the following test
    operations:
    - If batteryPercentages[i] is greater than 0:
        - Increment the count of tested devices.
        - Decrease the battery percentage of all devices with indices j in the range [i + 1, n - 1]
            by 1, ensuring their battery percentage never goes below 0,
            i.e, batteryPercentages[j] = max(0, batteryPercentages[j] - 1).
        - Move to the next device.
    - Otherwise, move to the next device without performing any test.

Return an integer denoting the number of devices that will be tested after performing the test
    operations in order.

Example 1:
    Input: batteryPercentages = [1,1,2,1,3]
    Output: 3
    Explanation: Performing the test operations in order starting from device 0:
    At device 0, batteryPercentages[0] > 0, so there is now 1 tested device, and
        batteryPercentages becomes [1,0,1,0,2].
    At device 1, batteryPercentages[1] == 0, so we move to the next device without testing.
    At device 2, batteryPercentages[2] > 0, so there are now 2 tested devices,
        and batteryPercentages becomes [1,0,1,0,1].
    At device 3, batteryPercentages[3] == 0, so we move to the next device without testing.
    At device 4, batteryPercentages[4] > 0, so there are now 3 tested devices,
        and batteryPercentages stays the same.
    So, the answer is 3.

Example 2:
    Input: batteryPercentages = [0,1,2]
    Output: 2
    Explanation: Performing the test operations in order starting from device 0:
    At device 0, batteryPercentages[0] == 0, so we move to the next device without testing.
    At device 1, batteryPercentages[1] > 0, so there is now 1 tested device,
        and batteryPercentages becomes [0,1,1].
    At device 2, batteryPercentages[2] > 0, so there are now 2 tested devices,
        and batteryPercentages stays the same.
    So, the answer is 2.

Constraints:
    - 1 <= n == batteryPercentages.length <= 100
    - 0 <= batteryPercentages[i] <= 100

A
    empty list?
        no
    list of size 1?
        if > 0 return 1 else 0
    list of all same value?
        possible, if value is 1 = only 1 tested if value >= len(arr), all tested
    can numbers in arr be 0?
        yes, skip

D:
                                      0 1 2 3 4
    Input: batteryPercentages = bp = [1,1,2,1,3]
    used = 0
    0
        bp[0] - used > 0 so test, used++
    1
        bp[1] - used = 0 no test
    2
        bp[2] - used > 0 so test, used++
    3
        bp[3] - used < 0 no test
    4
        bp[4] - used > 0 so test, used++
    return 3

P:
    used = 0
    for index in range(batteryPercentages):
        if batteryPercentages[index] - used > 0:
            used++
    return used

O:
    time: O(n)
    spac: O(1)

T:
    [1,1,2,1,3] 3
    [0,1,2] 2
    [1,1], 1
    [1,1,1], 1
    [1,2], 1
    [2,2,2], 2
    [3,3,3], 3
"""

from typing import List


class Solution:
    def countTestedDevices(self, batteryPercentages: List[int]) -> int:
        used = 0
        for index in range(len(batteryPercentages)):
            if batteryPercentages[index] - used > 0:
                used += 1
        return used


cases = [
    ([1, 1, 2, 1, 3], 3),
    ([0, 1, 2], 2),
    ([1, 1], 1),
    ([1, 1, 1], 1),
    ([1, 2], 2),
    ([2, 1], 1),
    ([2, 2, 2], 2),
    ([3, 3, 3], 3),
]

sol = Solution()
for case, exp in cases:
    assert (
        got := sol.countTestedDevices(case)
    ) == exp, f"Failed case ({case}) - expecting ({exp}), got ({got})."

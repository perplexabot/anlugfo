"""
The Leetcode file system keeps a log each time some user performs a change folder operation.

The operations are described below:
    - "../" : Move to the parent folder of the current folder. (If you are already in the main
        folder, remain in the same folder).
    - "./" : Remain in the same folder.
    - "x/" : Move to the child folder named x (This folder is guaranteed to always exist).

You are given a list of strings logs where logs[i] is the operation performed by the user at the
    ith step.

The file system starts in the main folder, then the operations in logs are performed.

Return the minimum number of operations needed to go back to the main folder after the change
    folder operations.

Example 1:
    Input: logs = ["d1/","d2/","../","d21/","./"]
    Output: 2
    Explanation: Use this change folder operation "../" 2 times and go back to the main folder.

Example 2:
    Input: logs = ["d1/","d2/","./","d3/","../","d31/"]
    Output: 3

Example 3:
    Input: logs = ["d1/","../","../","../"]
    Output: 0

Constraints:
    - 1 <= logs.length <= 10**3
    - 2 <= logs[i].length <= 10
    - logs[i] contains lowercase English letters, digits, '.', and '/'.
    - logs[i] follows the format described in the statement.
    - Folder names consist of lowercase English letters and digits.

A:
    what happens if the first op is ../?
        do we need to know the dir struct that contains main folder?
            no?
        apparently doing ../ past main is allowable and shoult be ignored...
        so yes possible to have ../ first, just don't do anythign with it
    each op is valid
        yes
    no ops?
        0
    1 op
        return depends on what the op is
    can a op contain "stringed" ops? (e.g: "../../")
        no
    ends at main
        return 0

D:
    Input: logs = ["d1/","d2/","../","d21/","./"]
    actions:
    d1/
            actions=1
    d2/
            actions=2
    ../
            actions=1
    d21/
            actions=2
    ./
            actions=2
    return 2


P:
    actions = 0
    for op in ops:
        if op == './'
            continue
        elif op == '../'
            actions -=1
        else
            actions +=1
    return actions

O:
    time: O(n)
    spac: O(1)

T:
    ["d1/","d2/","../","d21/","./"], 2
    ["d1/","d2/","./","d3/","../","d31/"], 3
    ["d1/","../","../","../"], 0
    ["d0/"], 1
    ["d0/", "d0/"], 2
    ["d0/", "d1/"], 2
    [], 0
    ["./"], 0
    ["./"], 0
"""


class Solution:
    def minOperations(self, logs: list[str]) -> int:
        actions = 0
        for op in logs:
            if op == './':
                continue
            elif op == '../':
                if actions > 0:
                    actions -= 1
            else:
                actions += 1
        return actions


cases = [
    (["d1/", "d2/", "../", "d21/", "./"], 2),
    (["d1/", "d2/", "./", "d3/", "../", "d31/"], 3),
    (["d1/", "../", "../", "../"], 0),
    (["d0/"], 1),
    (["d0/", "d0/"], 2),
    (["d0/", "d1/"], 2),
    ([], 0),
    (["./"], 0),
    (["./"], 0),
    (["./", "wz4/", "../", "mj2/", "../", "../", "ik0/", "il7/"], 2),
]

sol = Solution()
for case, exp in cases:
    assert (
        got := sol.minOperations(case)
    ) == exp, f"Failed case ({case}) - expecting ({exp}), got ({got})."

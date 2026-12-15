"""
Given the root of a binary tree, invert the tree, and return its root.

Example 1:
    Input: root = [4,2,7,1,3,6,9]
    Output: [4,7,2,9,6,3,1]

Example 2:
    Input: root = [2,1,3]
    Output: [2,3,1]

Example 3:
    Input: root = []
    Output: []

Constraints:
    - The number of nodes in the tree is in the range [0, 100].
    - -100 <= Node.val <= 100

A:
    empty tree
        return null
    one node tree
        return node
    if a node has a null and a valid child, are they also inverted
        yes
    in place
        yes

D:
    Input: root = [2,1,3]
    2
        1 swap 3
    1
    3

P:
    Q = [root]
    while Q:
        curr = Q.pop(0)
        if curr.left:
            Q.append(curr.left)
        if curr.right:
            Q.append(curr.right)

        curr.left, curr.right = curr.right, curr.left

O:
    O(V+E), O(1)

T:
    [4,2,7,1,3,6,9], [4,7,2,9,6,3,1]
    [2,1,3], [2,3,1]
    [], []
    [1], [1]
    [1,null,2], [1,2,null]
"""

from collections import deque


def listToTree(l):
    if not l:
        return None

    def helper(i):
        n = TreeNode(l[i])
        if (i * 2) + 1 < len(l) and l[(i * 2) + 1]:
            n.left = helper((i * 2) + 1)
        if (i * 2) + 2 < len(l) and l[(i * 2) + 2]:
            n.right = helper((i * 2) + 2)
        return n

    n = helper(0)
    return n


def treeToList(r):
    Q = deque([r])
    l = []
    while Q:
        curr = Q.popleft()

        if curr:
            l.append(curr.val)

            if curr.left:
                Q.append(curr.left)
            else:
                Q.append(None)

            if curr.right:
                Q.append(curr.right)
            else:
                Q.append(None)
    return l


def printTree(r):
    Q = deque([r])
    while Q:
        curr = Q.popleft()

        if curr:
            print(curr.val)

            if curr.left:
                Q.append(curr.left)
            else:
                Q.append(None)
            if curr.right:
                Q.append(curr.right)
            else:
                Q.append(None)


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        if not root:
            return root

        Q = deque([root])
        while Q:
            curr = Q.popleft()
            if curr.left:
                Q.append(curr.left)
            if curr.right:
                Q.append(curr.right)

            curr.left, curr.right = curr.right, curr.left
        return root


cases = [
    (listToTree([4, 2, 7, 1, 3, 6, 9]), [4, 7, 2, 9, 6, 3, 1]),
    (listToTree([2, 1, 3]), [2, 3, 1]),
    (listToTree([]), []),
    (listToTree([1]), [1]),
    (listToTree([1, None, 2]), [1, 2, None]),
]

sol = Solution()
for case, exp in cases:
    e = treeToList(listToTree(exp))
    assert (
        got := treeToList(sol.invertTree(case))
    ) == e, f"Failed case ({treeToList(case)}) - expecting ({e}), got ({got})."

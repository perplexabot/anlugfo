"""
You are given two binary trees root1 and root2.

Imagine that when you put one of them to cover the other, some nodes of the two trees are overlapped
    while the others are not. You need to merge the two trees into a new binary tree. The merge rule
    is that if two nodes overlap, then sum node values up as the new value of the merged node.
    Otherwise, the NOT null node will be used as the node of the new tree.

Return the merged tree.

Note: The merging process must start from the root nodes of both trees.

Example 1:

    Input: root1 = [1,3,2,5], root2 = [2,1,3,null,4,null,7]

             0 1 2 3 4 5    6
    Output: [3,4,5,5,4,null,7]

             node left right
             0    1    2
             1    3    4
             2    5    6
             3    N    N
             node at i
                left child at 2*i?
                right child at 2*i + 1


Example 2:
    Input: root1 = [1], root2 = [1,2]
    Output: [2,2]

Constraints:
    - The number of nodes in both trees is in the range [0, 2000].
    - -10**4 <= Node.val <= 10**4

A:
    one of the trees is null
        possible, then the merge equals the other
    both null
        return null
    values always summable?
        yes
    return  new struct or reuse
        new

D:
    Input: root1 = [1,3,2,5], root2 = [2,1,3,null,4,null,7]
    bfs:
        1 and 2         = 3
        3 and 1         = 4
        2 and 3         = 5
        5 and null      = 5
        4 and null      = 4
        null and null   = null
        null and 7      = 7

P:
    Q0 = [(root0, None)]
    Q1 = [(root1, None)]
    new = None

    while Q0 or Q1:
        c0, parent, left = q0.pop
        c1, parent, left = q1.pop
        if c0 and c1:
            new = TreeNode(c0+c1, None, None)

        if c0 and not c1
            new = TreeNode(c0, None, None)

        if c1 and not c0
            new = TreeNode(c1, None, None)

        if parent:
            if left:
                parent.left = new
            else
                parent.right = new

        if c0
            Q0.append((c0.left, new, left))
            Q0.append((c0.right, new, right))
        else
            Q0.append(None)

        if c1
            Q1.append((c1.left, new, left))
            Q1.append((c1.right, new, left))
        else
            Q1.append(None)

O:
    time = O(V+E)
    spac = O(V+E)

T:
    [1,3,2,5], [2,1,3,null,4,null,7], [3,4,5,5,4,null,7]
    [1], [1,2], [2,2]
    [], [], []
    [], [1], [1]
    [1], [], [1]
    [1], [1], [1]
    [1], [2], [3]
"""

from collections import deque


def treeToList(root):
    if not root:
        return []

    l = []
    q = deque([root])
    while q:
        curr = q.popleft()
        l.append(curr.val)
        if curr.left:
            q.append(curr.left)
        if curr.right:
            q.append(curr.right)
    return l


def printTree(r):
    if not r:
        return

    q = deque([r])
    while q:
        curr = q.popleft()
        print(curr.val if curr else 'null', end=' ')
        if curr:
            if curr.left:
                q.append(curr.left)
            else:
                q.append(None)
            if curr.right:
                q.append(curr.right)
            else:
                q.append(None)
    print()


def listToTree(lt):
    if not lt:
        return None

    def build(i):
        n = None
        if i < len(lt):
            if lt[i]:
                n = TreeNode(lt[i], None, None)
                n.left = build((2 * i) + 1)
                n.right = build((2 * i) + 2)

        return n

    return build(0)


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def mergeTrees(self, root1: TreeNode | None, root2: TreeNode | None) -> TreeNode | None:
        def helper(r0, r1):
            if not r0 and not r1:
                return None

            if r0 and r1:
                n = TreeNode(r0.val + r1.val)
            else:
                n = TreeNode(r0.val if r0 else r1.val)

            n.left = helper(r0.left if r0 else None, r1.left if r1 else None)
            n.right = helper(r0.right if r0 else None, r1.right if r1 else None)
            return n

        return helper(root1, root2)


cases = [
    (
        listToTree([1, 3, 2, 5]),
        listToTree([2, 1, 3, None, 4, None, 7]),
        listToTree([3, 4, 5, 5, 4, None, 7]),
    ),
    (listToTree([1]), listToTree([1, 2]), listToTree([2, 2])),
    (listToTree([]), listToTree([]), listToTree([])),
    (listToTree([]), listToTree([1]), listToTree([1])),
    (listToTree([1]), listToTree([]), listToTree([1])),
    (listToTree([1]), listToTree([1]), listToTree([2])),
    (listToTree([1]), listToTree([2]), listToTree([3])),
]

sol = Solution()
for r0, r1, exp in cases:
    assert (got := treeToList(sol.mergeTrees(r0, r1))) == treeToList(
        exp
    ), f"case ({treeToList(r0)} | {treeToList(r1)}) - expecting ({treeToList(exp)}), got({got})"

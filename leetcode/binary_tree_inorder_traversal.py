"""
Given the root of a binary tree, return the inorder traversal of its nodes' values.

Example 1:
    Input: root = [1,null,2,3]
    Output: [1,3,2]

Example 2:
    Input: root = [1,2,3,4,5,null,8,null,null,6,7,9]
    Output: [4,2,6,5,7,1,3,9,8]

Example 3:
    Input: root = []
    Output: []

Example 4:
    Input: root = [1]
    Output: [1]

Constraints:
    - The number of nodes in the tree is in the range [0, 100].
    - -100 <= Node.val <= 100

Follow up: Recursive solution is trivial, could you do it iteratively?

A:
    empty root?
        possible, return empty
    one node
        simple case
    values of node are ints?
        yes

D:
    Input: root = [1,2,3,4,5,null,8,null,null,6,7,9]
    4 2 6 5 7 1 3 9 8

P:
    // recursive
    ans = []
    func helper(node)
        if null:
            return

        helper(node.left)
        ans.append(node.val)
        helper(node.rigt)
    return ans

    // non recursive
    f = []
    k = []
    curr = head
    while curr or k:
        while curr:
            k.append(curr)
            curr = curr.left

        curr = k.pop
        f.append(curr.val)
        curr = curr.righ

    return f


O:
    // recursive
    T(n)    = 1O(1) + 2T(n/2),        T(1) = O(1)
            = 3O(1) + 4T(n/4)
            = (2**k - 1)O(1) + (2**k)T(n/(2**k))
            T(1) = T(n/(2**k)) => 1 = n/(2**k) => 2**k = n => k = ln(n)/ln(2) = ln2(n)

    T(n) = (n-1)O(1) + n(T(1)) = nO(1) = n
    so O(n) is time complexity

    // non recursive
    same as above

T:
    stuff

"""


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        ans = []

        if not root:
            return []

        def helper(node):
            if node is None:
                return

            helper(node.left)
            ans.append(node.val)
            helper(node.right)

        helper(root)
        return ans


sol = Solution()
t = TreeNode(1, None, TreeNode(2, TreeNode(3), None))
print(sol.inorderTraversal(t))

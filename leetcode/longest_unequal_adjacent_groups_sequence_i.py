"""
You are given a string array words and a binary array groups both of length n.
A of words is alternating if for any two consecutive strings in the sequence, their corresponding
    elements at the same indices in groups are different (that is, there cannot be consecutive 0
    or 1).
Your task is to select the longest alternating subsequence from words.
Return the selected subsequence. If there are multiple answers, return any of them.
Note: The elements in words are distinct.

Example 1:
    Input: words = ["e","a","b"], groups = [0,0,1]
    Output: ["e","b"]
    Explanation: A subsequence that can be selected is ["e","b"] because groups[0] != groups[2].
        Another subsequence that can be selected is ["a","b"] because groups[1] != groups[2]. It
        can be demonstrated that the length of the longest subsequence of indices that satisfies
        the condition is 2.

Example 2:
    Input: words = ["a","b","c","d"], groups = [1,0,1,1]
    Output: ["a","b","c"]
    Explanation: A subsequence that can be selected is ["a","b","c"] because groups[0] != groups[1]
        and groups[1] != groups[2]. Another subsequence that can be selected is ["a","b","d"]
        because groups[0] != groups[1] and groups[1] != groups[3]. It can be shown that the length
        of the longest subsequence of indices that satisfies the condition is 3.

Constraints:
    - 1 <= n == words.length == groups.length <= 100
    - 1 <= words[i].length <= 10
    - groups[i] is either 0 or 1.
    - words consists of distinct strings.
    - words[i] consists of lowercase English letters.

A:
    can n b 0?
        no
    what if n is 1
        return list
    what if n is 2
        if groups has 0 and 1, return original list in any order
        if groups has only 0 or only 1, return empty
    what if n is 3
        solve
    could groups have all 0s or all 1s?
        yes, return empty
    order matters?
        yes - permutations

D:
    Input: words = ["a","b","c","d"], groups = [1,0,1,1]
    final = [words[0]]
    need = 1-1 = 0

    i = 1
        final.append(words[1])
        need 1 - 0 = 1
    i = 2
        final.append(words[2])
        need 1 - 1 = 0

T:
    (["e","a","b"], [0,0,1], ["e","b"]),
    (["a","b","c","d"], [1,0,1,1], ["a","b","c"]),
    (["a"], [1], ["a"]),
    (["a"], [0], ["a"]),
    (["a","b"], [0,0], []),
    (["a","b"], [1,1], []),
    (["a","b"], [0,1], ["a", "b"]),
    (["a","b"], [1,0], ["a", "b"]),
"""

from typing import List


class Solution:
    def getLongestSubsequence(self, words: List[str], groups: List[int]) -> List[str]:
        final = [words[0]]
        need = 1 - groups[0]

        for i in range(1, len(words)):
            if groups[i] == need:
                final.append(words[i])
                need = 1 - need
        return final


cases = [
    ((["e", "a", "b"], [0, 0, 1]), ["e", "b"]),
    ((["a", "b", "c", "d"], [1, 0, 1, 1]), ["a", "b", "c"]),
    ((["a"], [1]), ["a"]),
    ((["a"], [0]), ["a"]),
    ((["a", "b"], [0, 0]), ["a"]),
    ((["a", "b"], [1, 1]), ["a"]),
    ((["a", "b"], [0, 1]), ["a", "b"]),
    ((["a", "b"], [1, 0]), ["a", "b"]),
]

sol = Solution()
for case, expected in cases:
    assert (
        got := sol.getLongestSubsequence(*case)
    ) == expected, f"Failed case ({case}) - expecting ({expected}), got ({got})."

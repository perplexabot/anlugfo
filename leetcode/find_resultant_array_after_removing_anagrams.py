"""
You are given a 0-indexed string array words, where words[i] consists of lowercase English letters.

In one operation, select any index i such that 0 < i < words.length and words[i - 1] and words[i]
    are anagrams, and delete words[i] from words. Keep performing this operation as long as you
    can select an index that satisfies the conditions.

Return words after performing all operations. It can be shown that selecting the indices for each
    operation in any arbitrary order will lead to the same result.

An Anagram is a word or phrase formed by rearranging the letters of a different word or phrase using
    all the original letters exactly once. For example, "dacb" is an anagram of "abdc".

Example 1:
    Input: words = ["abba","baba","bbaa","cd","cd"]
    Output: ["abba","cd"]
    Explanation:
    One of the ways we can obtain the resultant array is by using the following operations:
    - Since words[2] = "bbaa" and words[1] = "baba" are anagrams, we choose index 2 and delete
        words[2]. Now words = ["abba","baba","cd","cd"].
    - Since words[1] = "baba" and words[0] = "abba" are anagrams, we choose index 1 and delete
        words[1]. Now words = ["abba","cd","cd"].
    - Since words[2] = "cd" and words[1] = "cd" are anagrams, we choose index 2 and delete
        words[2]. Now words = ["abba","cd"].
    We can no longer perform any operations, so ["abba","cd"] is the final answer.

Example 2:
    Input: words = ["a","b","c","d","e"]
    Output: ["a","b","c","d","e"]
    Explanation:
    No two adjacent strings in words are anagrams of each other, so no operations are performed.

Constraints:
    - 1 <= words.length <= 100
    - 1 <= words[i].length <= 10
    - words[i] consists of lowercase English letters.

A:
    no words?
        no
    words of size 1
        yes, return it
    words of size 2
        either return as is or empty
    can words be size 1
        yes
    can words be size 0
        no
    can words contain digits
        no
    repeats
        who cares
    all the same anargram
        odd return single anagram, even return empty
    no anagrams
        return as is
    if the returning strings are not treated as sets (anagram) - one may arrive to different answers
        example:
            ["abc", "cba", "bca"]
            choose two and kill one (choosing index, 1 and 2)
            ["abc", "bca"]
            choose two and kill one
            can lead to either ["bca"] or ["abc"]
            which one to choose?
            guessing the checker does [set(x) for x in answer] ?

D:
                     0     1      2      3      4    5     6
    Input: words = ["cc", "abba","baba","bbaa","cd","cd", "cc"]
    index 0
        index 1 anagram with? no, index++
    index 1
        index 2 anagram with? yes, remove 2
        words = ["cc", "abba", "bbaa","cd","cd", "cc"]
    index 1
        index 2 anagram with? yes, remove 2
        words = ["cc", "abba", "cd","cd", "cc"]
    index 1
        index 2 anagram with? no, index++
    index 2
        index 3 anagram with? yes, remove 3
        words = ["cc", "abba", "cd", "cc"]
    index 2
        index 3 anagram with? no, index++
    index 3
        len(words) - 1 == 3. return words

P:
    if len(words) < 2: return words

    i = 1
    while i < len(words):
        if anagram(words[i], words[i-1]):
            remove words[i]   // this is costly, set to -1 to make uncostly? (or use linked list)
        else:
            i++

O:
    can make removes O(1) by using linked lists, but python requires that i build it from scratch
    just trying to warm up, so staying with the expensive element remove which is O(n) using lists

    using expensive list removes
        time: O(n**2)
        spac: O(1)

    using linked lists:
        time: O(n)
        spac: O(n)

    could also cash the Counter entries rather than recalculating
        skipping in favor or limiting time to warm up
T:
    ["abba","baba","bbaa","cd","cd"],["abba","cd"]
    ["a","b","c","d","e"],["a","b","c","d","e"]
    ["cc", "abba","baba","bbaa","cd","cd", "cc"],["cc", "abba", "cd", "cc"]
    ["a"], ["a"]
    ["ab"], ["ab"]
    ["ba"], ["ab"]
    ["ba", "ab"], ["ba"]
    ["ab", "ba"], ["ab"]
"""

from collections import Counter


class Solution:
    def removeAnagrams(self, words: list[str]) -> list[str]:
        i = 1
        while i < len(words):
            if Counter(words[i]) == Counter(words[i - 1]):
                del words[i]
            else:
                i += 1
        return words


cases = [
    (["abba", "baba", "bbaa", "cd", "cd"], ["abba", "cd"]),
    (["a", "b", "c", "d", "e"], ["a", "b", "c", "d", "e"]),
    (["cc", "abba", "baba", "bbaa", "cd", "cd", "cc"], ["cc", "abba", "cd", "cc"]),
    (["a"], ["a"]),
    (["ab"], ["ab"]),
    (["ba"], ["ba"]),
    (["ba", "ab"], ["ba"]),
    (["ab", "ba"], ["ab"]),
]

sol = Solution()
for case, expected in cases:
    cc = list(case)
    assert (
        got := sol.removeAnagrams(case)
    ) == expected, f"Failed case ({cc}) - expecting ({expected}, got ({got})."

"""
Given a string s and a dictionary of strings wordDict, return true if s can be segmented into a
    space-separated sequence of one or more dictionary words.

Note that the same word in the dictionary may be reused multiple times in the segmentation.



Example 1:
    Input: s = "leetcode", wordDict = ["leet","code"]
    Output: true
    Explanation: Return true because "leetcode" can be segmented as "leet code".

Example 2:
    Input: s = "applepenapple", wordDict = ["apple","pen"]
    Output: true
    Explanation: Return true because "applepenapple" can be segmented as "apple pen apple".
    Note that you are allowed to reuse a dictionary word.

Example 3:
    Input: s = "catsandog", wordDict = ["cats","dog","sand","and","cat"]
    Output: false

Constraints:
    - 1 <= s.length <= 300
    - 1 <= wordDict.length <= 1000
    - 1 <= wordDict[i].length <= 20
    - s and wordDict[i] consist of only lowercase English letters.
    - All the strings of wordDict are unique.

A:
    len(s) is 0
        no
    len(s) is 1
        yes, must exist in dict
    can the formed segmented have junk at the end?
        s="a" dict=["ab"], no.
    empty dict
        return false
    all words larger than s
        return false

D:
    Input: s = "leetcode", wordDict = ["leet","code"]
    l
    le
    lee
    leet
        c
        co
        cod
        code
            return true

P:
    # no for loop
    def break(st, en, s, words)
        if st == len(s):
            return true
        if en == len(s):
            return false

        if s[st:en] in words:
            break(en,en+1, s, words)
        break(st, en+1, s, words)

    break(0,1,s, words)

O:
    worst case, n = len(s), m = len(words)
    T(st,en) = O(1) + T(en,en+1) + T(st,en+1)
        let = t = en-st
    T(t)     = O(1) + T(1)       + T(t+1),          T(0) = O(1)
    T(t)     = O(1) + T(1)       + T(t+1)
             = O(1) + T(t+1)                        k = 0

             = O(1) + (O(1) + T(t+2))               k = 1
             = O(1) + (O(1) + (O(1) + T(t+3))       k = 2
             = (k+1)O(1) + T(t+k+1)

T:
    "leetcode", ["leet","code"], true
    "applepenapple", ["apple","pen"], true
    "catsandog", ["cats","dog","sand","and","cat"], false
    "ab", ["a","c",b"], true
    "ab", ["b","c",a"], true
    "aa", ["b","c",a"], true
    "aa", ["b","c"], false
    "aba", ["a","b"], true
    "aba", ["ab","c"], false
    "aba", ["a", "ab","c"], true
"""


class Solution:
    # memoized version / no for loop
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        dp = {}

        def bbb(st, en, s, words):
            if st == len(s):
                return True
            if en > len(s):
                return False

            if (st, en) in dp:
                return False

            if s[st:en] in words:
                if bbb(en, en + 1, s, words):
                    return True
                else:
                    dp[(st, en)] = False

            return bbb(st, en + 1, s, words)

        return bbb(0, 1, s, set(wordDict))


cases = [
    ("leetcode", ["leet", "code"], True),
    ("applepenapple", ["apple", "pen"], True),
    ("catsandog", ["cats", "dog", "sand", "and", "cat"], False),
    ("ab", ["a", "c", "b"], True),
    ("ab", ["b", "c", "a"], True),
    ("aa", ["b", "c", "a"], True),
    ("aa", ["b", "c"], False),
    ("aba", ["a", "b"], True),
    ("aba", ["ab", "c"], False),
    ("aba", ["a", "ab", "c"], True),
    (
        "aaaaaaaaaaaaaaaaaaaaaaaab",
        [
            "a",
            "aa",
            "aaa",
            "aaaa",
            "aaaaa",
            "aaaaaa",
            "aaaaaaa",
            "aaaaaaaa",
            "aaaaaaaaa",
            "aaaaaaaaaa",
        ],
        False,
    ),
]

sol = Solution()
for (*case, exp) in cases:
    assert (
        got := sol.wordBreak(*case)
    ) == exp, f"Failed case ({case}) - expecting ({exp}), got ({got})."

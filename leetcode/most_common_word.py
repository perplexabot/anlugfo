"""
Given a string paragraph and a string array of the banned words banned, return the most frequent
    word that is not banned. It is guaranteed there is at least one word that is not banned, and
    that the answer is unique.

The words in paragraph are case-insensitive and the answer should be returned in lowercase.

Note that words can not contain punctuation symbols.



Example 1:
    Input: paragraph = "Bob hit a ball, the hit BALL flew far after it was hit.", banned = ["hit"]
    Output: "ball"
    Explanation:
        "hit" occurs 3 times, but it is a banned word.
        "ball" occurs twice (and no other word does), so it is the most frequent non-banned word
            in the paragraph.
        Note that words in the paragraph are not case sensitive,
        that punctuation is ignored (even if adjacent to words, such as "ball,"),
        and that "hit" isn't the answer even though it occurs more because it is banned.

Example 2:
    Input: paragraph = "a.", banned = []
    Output: "a"

Constraints:
    - 1 <= paragraph.length <= 1000
    - paragraph consists of English letters, space ' ', or one of the symbols: "!?',;.".
    - 0 <= banned.length <= 100
    - 1 <= banned[i].length <= 10
    - banned[i] consists of only lowercase English letters.

A:
    no banned words:
        no problem
    empty para
        not possible
    how are words separated?
        by anything other than an enlgih letter (could be sequential non english letters too)
    what are english letters?
        lower case adn upper
    if a word W in paragraph is tolower(W) == banned[i] but W != banned[i], should W be banned?
        yes?
        can force paragraph to lower?
            yes
        yes
    can a word contain one of the special characters?
        no
    sequential puncs?
        yes?
    what if multiple have same count?
        answer is unique

D:
    "hello world, bye World", banned=["world","bye"]
    hello   1
    world   2 x
    bye     1 x
    return "hello"

P:
    cnt = defaultdict(int)
    ans = None
    for word in words:
        w = clean(word)
        if w not in banned:
            cnt[w]++
            if cnt[w] > m
                ans = w
    return ans

O:
    O(n), O(n)

T:
    "Bob hit a ball, the hit BALL flew far after it was hit.", ["hit"], "ball"
    "a.", [], "a"
    "hello world, bye World", ["world","bye"], "hello"
    "hello world, bye World", ["world","hello"], "bye"
    "hello world, bye World", ["bye","hello"], "world"
    "hello world, bye World", ["bye"], "world"
    "hello world, bye World", ["hi"], "world"
    "hello world, bye World", [], "world"
    "hello world, bye World", [""], "world"
"""

from collections import defaultdict


class Solution:
    def mostCommonWord(self, paragraph: str, banned: list[str]) -> str:
        mx = 0
        ans = None
        p = "!?',;."
        ps = set(p)
        banned = set(banned)
        cnt = defaultdict(int)

        norm = ''.join([c.lower() if c not in ps else ' ' for c in paragraph])

        for word in norm.split():
            if word not in banned:
                cnt[word] += 1
                if cnt[word] > mx:
                    mx = cnt[word]
                    ans = word
        return ans


cases = [
    ("Bob hit a ball, the hit BALL flew far after it was hit.", ["hit"], "ball"),
    ("a.", [], "a"),
    ("hello world, bye World", ["world", "bye"], "hello"),
    ("hello world, bye World", ["world", "hello"], "bye"),
    ("hello world, bye World", ["bye", "hello"], "world"),
    ("hello world, bye World", ["bye"], "world"),
    ("hello world, bye World", ["hi"], "world"),
    ("hello world, bye World", [], "world"),
    ("hello world, bye World", [""], "world"),
    ("a b.b", [], "b"),  # failed
]
sol = Solution()

for (*case, exp) in cases:
    assert (
        got := sol.mostCommonWord(*case)
    ) == exp, f"Failed case ({case}) - expecting ({exp}), got ({got})."

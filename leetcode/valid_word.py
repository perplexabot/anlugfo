"""
A word is considered valid if:
    - It contains a minimum of 3 characters.
    - It contains only digits (0-9), and English letters (uppercase and lowercase).
    - It includes at least one vowel.
    - It includes at least one consonant.
You are given a string word.
Return true if word is valid, otherwise, return false.

Notes:
    - 'a', 'e', 'i', 'o', 'u', and their uppercases are vowels.
    - A consonant is an English letter that is not a vowel.

Example 1:
    Input: word = "234Adas"
    Output: true
    Explanation:
        This word satisfies the conditions.

Example 2:
    Input: word = "b3"
    Output: false
    Explanation:
        The length of this word is fewer than 3, and does not have a vowel.

Example 3:
    Input: word = "a3$e"
    Output: false
    Explanation:
        This word contains a '$' character and does not have a consonant.

Constraints:
    - 1 <= word.length <= 20
    - word consists of English uppercase and lowercase letters, digits, '@', '#', and '$'.

A:
    word empty
        no

D:
    Input: word = "a3$e"
    a good
    3 good
    $ bad return false

P:
    vowels = [a e i o u]
    bad = [@ # $]
    cnt = 0
    for c in word:
        if c in bad:
            return false
        if c in vowels
            vowle = true
        if c in consanants
            cons = true
        cnt++
    return true if cnt > 2 and vowle and cons

O:
    O(n) O(1)

T:
    "234Adas" tput: true
    "b3" false
    "a3$e" false
    "a" false
    "aaa" false
    "aAa" false
    "666" false
    "6$6" false
    "ac6" true
    "acc" true
    "acC" true
    "aC6" true
    "Ac6" true
"""

import string


class Solution:
    def isValid(self, word: str) -> bool:
        bad = set([x for x in '@#$'])
        w = word.lower()
        vowels = set([c for c in 'aeiou'])
        conss = set(string.ascii_lowercase) - vowels

        vowel = False
        cons = False
        cnt = 0
        for c in w:
            if c in bad:
                return False
            if c in vowels:
                vowel = True
            if c in conss:
                cons = True
            cnt += 1
        return cnt > 2 and vowel and cons


cases = [
    ("234Adas", True),
    ("b3", False),
    ("a3$e", False),
    ("a", False),
    ("aaa", False),
    ("aAa", False),
    ("666", False),
    ("6$6", False),
    ("ac6", True),
    ("acc", True),
    ("acC", True),
    ("aC6", True),
    ("Ac6", True),
]

sol = Solution()
for case, exp in cases:
    assert (
        got := sol.isValid(case)
    ) == exp, f"Failed case ({case}) - expecting ({exp}), got ({got})."

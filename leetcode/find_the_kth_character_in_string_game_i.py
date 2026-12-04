"""
Alice and Bob are playing a game. Initially, Alice has a string word = "a".
You are given a positive integer k.
Now Bob will ask Alice to perform the following operation forever:
    - Generate a new string by changing each character in word to its next character in the English
        alphabet, and append it to the original word.

For example, performing the operation on "c" generates "cd" and performing the operation on "zb"
    generates "zbac".

Return the value of the kth character in word, after enough operations have been done for word to
    have at least k characters.

Example 1:
    Input: k = 5
    Output: "b"
    Explanation:
        Initially, word = "a". We need to do the operation three times:
            Generated string is "b", word becomes "ab".
            Generated string is "bc", word becomes "abbc".
            Generated string is "bccd", word becomes "abbcbccd".

Example 2:
    Input: k = 10
    Output: "c"

Constraints:
    - 1 <= k <= 500

A:
    so 'z' wraps to 'a'?
        yes
    caps or only lower?
        probably does't matter - question says nothing
        it always starts with 'a'
    empty string
        just return?
    k = 0?
        no
    k is negative
        no
    for a string of size n, at what iteration is gaurenteed to have a kth element?
        growth in size : 1, 2, 4, 8, 16 ...
                     =>  2**0, 2**1, 2**2, 2**4 ...

            2**i = k
        =>  i = ln(k) / ln(2)
        =>  i = log2(k)      ????

D:
    word = "a", k = 10
    imax = log2(10) = 3.3

    i = 0
        ab                  len: 2
    i = 1
        abbc                len: 4
    i = 2
        abbcbccd            len: 8
    i = 3
        abbcbccdbccdcdde    len: 16
        0123456789012345
                  *
    return c

P:
    letters = [0]
    for i in range(log2(k)):
        for j in range(len(letters)):
            letters.append((letters[j] + 1) % 26)
    return chr(ord('a') + letters[k])

O:
    spac:
        O( 2**log2(k) ) = O(k) ???
    time:
        T = 1 + 2 + 4 + ... + 2**logk
        T = 2**0 + 2**1 + ... + 2**logk
          = sum(2**i, 0, log2k)
          = geometric series
          = (2**(logk + 1) - 1) / (2 - 1)
          = 2k - 1
        => O(2k + 1)
        => O(k)

T:
    5, "b"
    10, "c"
    1, "a"
    2, "b"
"""

from math import log


class Solution:
    def kthCharacter(self, k: int) -> str:
        letters = [0]
        for i in range(int(log(k, 2)) + 1):
            for j in range(len(letters)):
                letters.append((letters[j] + 1) % 26)
        return chr(ord('a') + letters[k - 1])


cases = [
    (5, "b"),
    (10, "c"),
    (1, "a"),
    (2, "b"),
]

sol = Solution()
for k, exp in cases:
    assert (got := sol.kthCharacter(k)) == exp, f"Failed ({k}) - expecting({exp}), got ({got})."

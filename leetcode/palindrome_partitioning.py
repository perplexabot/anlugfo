"""
Given a string s, partition s such that every of the partition is a . Return all possible palindrome
    partitioning of s.

Example 1:
    Input: s = "aab"
    Output: [["a","a","b"],["aa","b"]]

Example 2:
    Input: s = "a"
    Output: [["a"]]

Constraints:
    - 1 <= s.length <= 16
    - s contains only lowercase English letters.

A:
    s = empty?
        no
    one char
        self
    2 char
        each char and check if s[:] is a palin
    lower only?
        yes
    order of list of partitions matter?
        guessing not

D:
    caaba
    ['c','a','a','b','a']
    ['c','aa', 'b', 'a']
    ['c','a','aba']

P:
    final = []
    sofar= []
    def palpart(s,start,end,sofar):
        if start == len(s)
            final.append(sofar[:])

        if s[start:end] is palindrome:
            sofar.append(s[start:end])
            palpart(s,end,len(s))
        else
            palpart(s,start,end-1,sofar)

            sofar.append(s[start:start+1])
            palpart(s,start+1,end,sofar)
            sofar.pop()

    palpart(s,0, len(s), sofar)

O:
    T(e-s) = O(1) + T(n-e) + T(e-1-s)
        n = e, and let t = e-s
    T(t)   = O(1) + T(e-e) + T(t-1), T(0) = O(1)
           = 2O(1) + T(t-1)                         = 2O(1) + T(t-1)
    T(t)   = 2O(1) + (2O(1) + T(t-2))               = 4O(1) + T(t-2)
           = 2O(1) + (2O(1) + (2O(1) + T(T-3)))     = 6O(1) + T(t-3)

    T(t-k) = 2**(k)O(1) + T(t-k-1)
        for T(0) = O(1)
    T(0) = T(t-k) = O(1) = 2**kO(1) + T(n-k-1)
                                        n-k-1 = 0
                                     => k = n-1

    T(t) = 2**(n-1)O(1) + T(t-n)
    for t=0:
        O(2**(n-1)) + T(-n) , T(-n) wtf!?


"""

from pprint import pprint


class Solution:
    def partition(self, s: str) -> list[list[str]]:
        final = []
        sofar = []

        def isPalindrome(s, start, end):
            while start < end:
                if s[start] != s[end - 1]:
                    return False
                start += 1
                end -= 1
            return True

        def palpart(s, start, end, sofar):
            if start == len(s):
                final.append(sofar[:])
                return

            if end <= start:
                return

            if isPalindrome(s, start, end):
                sofar.append(s[start:end])
                palpart(s, end, len(s), sofar)
                sofar.pop()

            palpart(s, start, end - 1, sofar)

        palpart(s, 0, len(s), sofar)
        return final


sol = Solution()

got = sol.partition("abaac")
pprint(got)

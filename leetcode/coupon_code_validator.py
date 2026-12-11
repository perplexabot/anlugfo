"""
You are given three arrays of length n that describe the properties of n coupons: code,
    businessLine, and isActive. The ith coupon has:

    - code[i]: a string representing the coupon identifier.
    - businessLine[i]: a string denoting the business category of the coupon.
    - isActive[i]: a boolean indicating whether the coupon is currently active.

A coupon is considered valid if all of the following conditions hold:
    - code[i] is non-empty and consists only of alphanumeric characters (a-z, A-Z, 0-9) and
        underscores (_).
    - businessLine[i] is one of the following four categories: "electronics", "grocery",
        "pharmacy", "restaurant".
    - isActive[i] is true.

Return an array of the codes of all valid coupons, sorted first by their businessLine in the order:
    "electronics", "grocery", "pharmacy", "restaurant", and then by code in lexicographical
    (ascending) order within each category.

Example 1:
    Input: code = ["SAVE20","","PHARMA5","SAVE@20"], businessLine = ["restaurant","grocery",
        "pharmacy","restaurant"], isActive = [true,true,true,true]

    Output: ["PHARMA5","SAVE20"]

    Explanation:
        - First coupon is valid.
        - Second coupon has empty code (invalid).
        - Third coupon is valid.
        - Fourth coupon has special character @ (invalid).

Example 2:
    Input: code = ["GROCERY15","ELECTRONICS_50","DISCOUNT10"], businessLine = ["grocery",
        "electronics","invalid"], isActive = [false,true,true]

    Output: ["ELECTRONICS_50"]
    Explanation:
        - First coupon is inactive (invalid).
        - Second coupon is valid.
        - Third coupon has invalid business line (invalid).

Constraints:
    - n == code.length == businessLine.length == isActive.length
    - 1 <= n <= 100
    - 0 <= code[i].length, businessLine[i].length <= 100
    - code[i] and businessLine[i] consist of printable ASCII characters.
    - isActive[i] is either true or false.


A:
    no coupons
        return empty
    one coupon
        nothing speceial
    can descriptions be empty
        yes
    all _ code?
        that is ok
    duplicate code?
        possible?

D:
    Input:
        code            = ["SAVE20","","PHARMA5","SAVE@20"],
        businessLine    = ["restaurant","grocery", "pharmacy","restaurant"],
        isActive        = [true,true,true,true]

        isActive
            0 yes
            1 yes
            2 yes
            3 yes
        businessline
            0 yes bucket 0
            1 yes bucket 1
            2 yes bucket 2
            3 yes bucket 0
        code
            bucket 0
                save20
                -
            bucket 1
                -
            bucket 2
                pharma5
        return [parham5, save20]

P:
    categories = {'electronics':[], 'grocery':[], 'pharmacy':[], 'restaurant':[]}
    for i in i's
        if not active, skip
        if in categories, append code to dict if valid
        for category in categories
            sort category by code
        return appended dict by order specified

    ---
    could also sort the initial list
    then do the category stuff


O:
    time:   O(n)
    spac:   O(n)

T:
    (["SAVE20","","PHARMA5","SAVE@20"], ["restaurant","grocery", "pharmacy","restaurant"], [true,true,true,true]), ["PHARMA5","SAVE20"]
    (["GROCERY15","ELECTRONICS_50","DISCOUNT10"], ["grocery", "electronics","invalid"], [false,true,true]), ["ELECTRONICS_50"]
    (["CODE"],["rando"], [true]), []
    (["CODE"],["restaurant"], [true]), ["CODE"]
    (["CODE"],["grocery"], [true]), ["CODE"]
    (["CODE"],["pharmacy"], [true]), ["CODE"]
    (["CODE"],["electronics"], [true]), ["CODE"]
    (["CODE"],["electronics"], [false]), []
    (["-CODE"],["electronics"], [true]), []
    (["CODE-"],["electronics"], [true]), []
    (["CODE2", "CODE1"],["electronics", "pharmacy"], [true, true]), ["CODE2", "CODE1"]
    (["CODE2", "CODE1"],["electronics", "electronics"], [true, true]), ["CODE1", "CODE2"]
"""

import string
from bisect import bisect


class Solution:
    def validateCoupons(
        self, code: List[str], businessLine: List[str], isActive: List[bool]
    ) -> List[str]:
        lines = {'electronics': [], 'grocery': [], 'pharmacy': [], 'restaurant': []}
        valids = set(string.ascii_letters).union(set(string.digits))
        for i in range(len(code)):
            if not isActive[i]:
                continue
            if businessLine[i] in lines and code[i]:
                s = set(code[i]) - set('_')
                if s.issubset(valids):
                    lines[businessLine[i]].append(code[i])
        final = []
        for k in lines:
            lines[k].sort()
            final.extend(lines[k])
        return final


# actual big O
#   time: O(n) + O(k*(n/k) log(n)) = O(nlogn)

sol = Solution()

cases = [
    (
        (
            ["SAVE20", "", "PHARMA5", "SAVE@20"],
            ["restaurant", "grocery", "pharmacy", "restaurant"],
            [True, True, True, True],
        ),
        ["PHARMA5", "SAVE20"],
    ),
    (
        (
            ["GROCERY15", "ELECTRONICS_50", "DISCOUNT10"],
            ["grocery", "electronics", "invalid"],
            [False, True, True],
        ),
        ["ELECTRONICS_50"],
    ),
    ((["CODE"], ["rando"], [True]), []),
    ((["CODE"], ["restaurant"], [True]), ["CODE"]),
    ((["CODE"], ["grocery"], [True]), ["CODE"]),
    ((["CODE"], ["pharmacy"], [True]), ["CODE"]),
    ((["CODE"], ["electronics"], [True]), ["CODE"]),
    ((["CODE"], ["electronics"], [False]), []),
    ((["-CODE"], ["electronics"], [True]), []),
    ((["CODE-"], ["electronics"], [True]), []),
    ((["CODE2", "CODE1"], ["electronics", "pharmacy"], [True, True]), ["CODE2", "CODE1"]),
    ((["CODE2", "CODE1"], ["electronics", "electronics"], [True, True]), ["CODE1", "CODE2"]),
]

for case, exp in cases:
    assert (
        got := sol.validateCoupons(*case)
    ) == exp, f"Failed case ({case}) - expecting ({exp}), got ({got})."

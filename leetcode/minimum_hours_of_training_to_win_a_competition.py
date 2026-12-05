"""
You are entering a competition, and are given two positive integers initialEnergy and
    initialExperience denoting your initial energy and initial experience respectively.

You are also given two 0-indexed integer arrays energy and experience, both of length n.

You will face n opponents in order. The energy and experience of the ith opponent is denoted by
    energy[i] and experience[i] respectively. When you face an opponent, you need to have both
    strictly greater experience and energy to defeat them and move to the next opponent if
    available.

Defeating the ith opponent increases your experience by experience[i], but decreases your energy by
    energy[i].

Before starting the competition, you can train for some number of hours. After each hour of
    training, you can either choose to increase your initial experience by one, or increase your
    initial energy by one.

Return the minimum number of training hours required to defeat all n opponents.

Example 1:
    Input: initialEnergy = 5, initialExperience = 3, energy = [1,4,3,2], experience = [2,6,3,1]
    Output: 8
    Explanation: You can increase your energy to 11 after 6 hours of training, and your experience
        to 5 after 2 hours of training.
        You face the opponents in the following order:
        - You have more energy and experience than the 0th opponent so you win.
          Your energy becomes 11 - 1 = 10, and your experience becomes 5 + 2 = 7.
        - You have more energy and experience than the 1st opponent so you win.
          Your energy becomes 10 - 4 = 6, and your experience becomes 7 + 6 = 13.
        - You have more energy and experience than the 2nd opponent so you win.
          Your energy becomes 6 - 3 = 3, and your experience becomes 13 + 3 = 16.
        - You have more energy and experience than the 3rd opponent so you win.
          Your energy becomes 3 - 2 = 1, and your experience becomes 16 + 1 = 17.
        You did a total of 6 + 2 = 8 hours of training before the competition, so we return 8.
        It can be proven that no smaller answer exists.

Example 2:
    Input: initialEnergy = 2, initialExperience = 4, energy = [1], experience = [3]
    Output: 0
        Explanation: You do not need any additional energy or experience to win the competition, so
            we return 0.

Constraints:
    - n == energy.length == experience.length
    - 1 <= n <= 100
    - 1 <= initialEnergy, initialExperience, energy[i], experience[i] <= 100

A:
    negatuve or zero init values?
        no
    no compettion
        return 0 (not possible)
    one compettion
        nothing special

D
                                                               0 1 2 3                 0 1 2 3
    Input: initialEnergy = 5, initialExperience = 3, energy = [1,4,3,2], experience = [2,6,3,1]
        self(en,ex) comptetion

    i = 0
        5,3         5 > 1, 3 > 2    5-1=4, 3+2=5
    i = 1
        4,5         4 > 4, 5 > 6    to make true, study+=3 5 > 4, 7 > 6     5-4=1,7+6=13
    i = 2
        1,13        1 > 3, 13 > 3   to make true, study+=3 4 > 3, 13 > 3    4-3=1,13+3=16
    i = 3
        1,16        1 > 2, 16 > 1   to make true, study+=2 3 > 2, 16 > 1    3-2=1,16+1=17
                                                  study =8

P:
    for comp in comps
        if comp.en > initen
            initen = comp.en + 1
            study += comp.en - initen + 1
        if comp.ex > initex
            initex = comp.ex + 1
            study += comp.ex - initex + 1
        initen -= comp.en
        initex += comp.ex

O:
    time:   O(n)
    spac:   O(1)

T:
    initen,initex,en,ex,expected
    (5, 3, [1,4,3,2], [2,6,3,1]), 8
    (2, 4, [1], [3]), 0
    (1, 1, [1], [1]), 2
    (2, 1, [1], [1]), 1
    (1, 2, [1], [1]), 1
    (2, 2, [1], [1]), 0
    (4, 3, [1,1,1],[1,1,1], 0
    (4, 3, [2,1,1],[1,1,1], 1
"""


class Solution:
    def minNumberOfHours(
        self, initialEnergy: int, initialExperience: int, energy: list[int], experience: list[int]
    ) -> int:
        study = 0
        for en, ex in zip(energy, experience):
            if en >= initialEnergy:
                study += (en - initialEnergy + 1)
                initialEnergy = en + 1
            if ex >= initialExperience:
                study += (ex - initialExperience + 1)
                initialExperience = ex + 1

            initialEnergy -= en
            initialExperience += ex
        return study


cases = [
    ((5, 3, [1, 4, 3, 2], [2, 6, 3, 1]), 8),
    ((2, 4, [1], [3]), 0),
    ((1, 1, [1], [1]), 2),
    ((2, 1, [1], [1]), 1),
    ((1, 2, [1], [1]), 1),
    ((2, 2, [1], [1]), 0),
    ((4, 3, [1, 1, 1], [1, 1, 1]), 0),
    ((4, 3, [2, 1, 1], [1, 1, 1]), 1),
]

sol = Solution()
for case, expected in cases:
    assert (
        got := sol.minNumberOfHours(*case)
    ) == expected, f"Failed case ({case}) - expecting ({expected}), got ({got})."

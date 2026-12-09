"""
There is a survey that consists of n questions where each question's answer is either 0 (no)
    or 1 (yes).

The survey was given to m students numbered from 0 to m - 1 and m mentors numbered from 0 to m - 1.
    The answers of the students are represented by a 2D integer array students where students[i] is
    an integer array that contains the answers of the ith student (0-indexed). The answers of the
    mentors are represented by a 2D integer array mentors where mentors[j] is an integer array that
    contains the answers of the jth mentor (0-indexed).

Each student will be assigned to one mentor, and each mentor will have one student assigned to them.
    The compatibility score of a student-mentor pair is the number of answers that are the same for
    both the student and the mentor.

    - For example, if the student's answers were [1, 0, 1] and the mentor's answers were [0, 0, 1],
        then their compatibility score is 2 because only the second and the third answers are the
        same.

You are tasked with finding the optimal student-mentor pairings to maximize the sum of the
    compatibility scores.

Given students and mentors, return the maximum compatibility score sum that can be achieved.

Example 1:
    Input: students = [[1,1,0],[1,0,1],[0,0,1]], mentors = [[1,0,0],[0,0,1],[1,1,0]]
    Output: 8
    Explanation: We assign students to mentors in the following way:
    - student 0 to mentor 2 with a compatibility score of 3.
    - student 1 to mentor 0 with a compatibility score of 2.
    - student 2 to mentor 1 with a compatibility score of 3.
    The compatibility score sum is 3 + 2 + 3 = 8.

Example 2:
    Input: students = [[0,0],[0,0],[0,0]], mentors = [[1,1],[1,1],[1,1]]
    Output: 0
    Explanation: The compatibility score of any student-mentor pair is 0.

Constraints:
    - m == students.length == mentors.length
    - n == students[i].length == mentors[j].length
    - 1 <= m, n <= 8
    - students[i][k] is either 0 or 1.
    - mentors[j][k] is either 0 or 1.

A:
    mentor? len always == students len?
        yes
    each entry in mentor and student has the same amount of answers?
        yes
    0 questions?
        not possible
    1 questions?
        yes
    no mentor/students?
        no
    1 mentor/student
        return compatibility for the mentor + student

D:
    Input: students = [[1,1,0],[1,0,1],[0,0,1]], mentors = [[1,0,0],[0,0,1],[1,1,0]]
    110
        100 2
        001 0
        110 3
    101
        100 2
        001 2
        110 1
    001
        100 1
        001 3
        110 0

P:
    def calcScore(l0,l1):
        return sum(!x^y for x,y in zip(l0,l1))

    maxSum = 0
    def backtrack(student, score, matched):
        if student == len(students):
            maxSum = max(maxSum, score)

        for mentor in mentors:
            if matched[mentor]:
                continue

            matched[mentor]=True
            score += calcScore(mentor,student)
            backtrack(student+1, score, matched)
            matched[mentor]=False

O
    T(n)    = O(1)

    T(t)    = (n-t-0)( O(1) + T(t+1) )
            = (n-t-0)O(1)                       + (n-t-0)T(t+1)
    T(t+1)  = (n-t-0)( O(1) + ((n-t-1)(O(1) + T(t+2))) )
            = (n-t-0)O(1) + (n-t-1)(n-t-0)O(1)    + (n-t-1)(n-t)T(t+2)
    T(t+k)  = ((n-t-0) + (n-t-1) +...+ (n-t-k))   + prod(n-t-i,i=0,i=k)T(t+k)

T:
    [[1,1,0],[1,0,1],[0,0,1]], [[1,0,0],[0,0,1],[1,1,0]], 8
    [[0,0],[0,0],[0,0]], [[1,1],[1,1],[1,1]], 0
    [[1]],[[1]], 1
    [[1]],[[0]], 0
    [[0,0],[1,1]],[[0,0],[1,1]], 4
    [[1,1],[0,0]],[[0,0],[1,1]], 4
    [[1,1],[1,1]],[[0,0],[1,1]], 2
    [[1,1],[1,1]],[[1,1],[0,0]], 2
    [[1,1],[1,1]],[[1,1],[1,1]], 4
"""


class Solution:
    def maxCompatibilitySum(self, students: list[list[int]], mentors: list[list[int]]) -> int:
        maxS = 0

        def backT(student, score, matched):
            nonlocal maxS
            if student == len(students):
                maxS = max(maxS, score)

            for mentor in range(len(mentors)):
                if matched[mentor]:
                    continue

                matched[mentor] = True
                backT(
                    student + 1,
                    score + sum(not (x ^ y) for x, y in zip(mentors[mentor], students[student])),
                    matched,
                )
                matched[mentor] = False

        matched = [0 for _ in range(len(mentors))]
        backT(0, 0, matched)
        return maxS

    def maxCompatibilitySumNoFor(self, students: list[list[int]], mentors: list[list[int]]) -> int:
        maxS = 0

        def backT(student, mentor, score, matched):
            nonlocal maxS
            if student == len(students):
                maxS = max(maxS, score)
                return

            if mentor == len(mentors):
                return

            backT(student, mentor + 1, score, matched)
            if not matched[mentor]:
                matched[mentor] = True
                backT(
                    student + 1,
                    0,
                    score + sum(not (x ^ y) for x, y in zip(mentors[mentor], students[student])),
                    matched,
                )
                matched[mentor] = False

        matched = [0 for _ in range(len(mentors))]
        backT(0, 0, 0, matched)
        return maxS


cases = [
    ([[1, 1, 0], [1, 0, 1], [0, 0, 1]], [[1, 0, 0], [0, 0, 1], [1, 1, 0]], 8),
    ([[0, 0], [0, 0], [0, 0]], [[1, 1], [1, 1], [1, 1]], 0),
    ([[1]], [[1]], 1),
    ([[1]], [[0]], 0),
    ([[0, 0], [1, 1]], [[0, 0], [1, 1]], 4),
    ([[1, 1], [0, 0]], [[0, 0], [1, 1]], 4),
    ([[1, 1], [1, 1]], [[0, 0], [1, 1]], 2),
    ([[1, 1], [1, 1]], [[1, 1], [0, 0]], 2),
    ([[1, 1], [1, 1]], [[1, 1], [1, 1]], 4),
]

sol = Solution()
for s, m, e in cases:
    assert (
        got := sol.maxCompatibilitySumNoFor(s, m)
    ) == e, f"Failed case ({s}, {m}) - expecting ({e}), got ({got})."

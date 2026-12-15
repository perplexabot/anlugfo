"""
Design a parking system for a parking lot. The parking lot has three kinds of parking spaces:
    big, medium, and small, with a fixed number of slots for each size.

Implement the ParkingSystem class:
    - ParkingSystem(int big, int medium, int small) Initializes object of the ParkingSystem class.
        The number of slots for each parking space are given as part of the constructor.
    - bool addCar(int carType) Checks whether there is a parking space of carType for the car
        that wants to get into the parking lot. carType can be of three kinds: big, medium, or
        small, which are represented by 1, 2, and 3 respectively. A car can only park in a parking
        space of its carType. If there is no space available, return false, else park the car in
        that size space and return true.

Example 1:
    Input
        ["ParkingSystem", "addCar", "addCar", "addCar", "addCar"]
        [[1, 1, 0], [1], [2], [3], [1]]
    Output
        [null, true, true, false, false]

    Explanation
        ParkingSystem parkingSystem = new ParkingSystem(1, 1, 0);
        parkingSystem.addCar(1); // return true because there is 1 available slot for a big car
        parkingSystem.addCar(2); // return true because there is 1 available slot for a medium car
        parkingSystem.addCar(3); // return false because there is no available slot for a small car
        parkingSystem.addCar(1); // return false because there is no available slot for a big car.
            It is already occupied.

Constraints:
    - 0 <= big, medium, small <= 1000
    - carType is 1, 2, or 3
    - At most 1000 calls will be made to addCar

A
    initial spots is 0?
        yes
    cartype not of big medium small
        not possible
    max amount of spots in lot per type?
        bounded by amount of calls made: 1000

D
        [[1, 1, 0], [1], [2], [3], [1]]
                     ok   ok   ok   X

P:
    spots
    if type in spots
        if spots[type] > 0
            minus
            return True
    return False

O:
    O(1),
    O(n), where n is amount of parking types

T:
        [[1, 1, 0], [1], [2], [3], [1]], [null, true, true, false, false]
        [[1,0,0],[1]], [null, true]
        [[1,0,0],[2]], [null, false]
        [[1,0,0],[3]], [null, false]
        [[0,1,0],[2]], [null, true]
        [[0,0,1],[3]], [null, true]
        [[1,0,0],[1],[1]] , [null, true, false]

"""


class ParkingSystem:

    def __init__(self, big: int, medium: int, small: int):
        self.spots = [0]
        self.spots.extend([big, medium, small])

    def addCar(self, carType: int) -> bool:
        if 0 < carType < 4 and self.spots[carType] > 0:
            self.spots[carType] -= 1
            return True
        return False


cases = [
    ([[1, 1, 0], [1], [2], [3], [1]], [None, True, True, False, False]),
    ([[1, 0, 0], [1]], [None, True]),
    ([[1, 0, 0], [2]], [None, False]),
    ([[1, 0, 0], [3]], [None, False]),
    ([[0, 1, 0], [2]], [None, True]),
    ([[0, 0, 1], [3]], [None, True]),
    ([[1, 0, 0], [1], [1]], [None, True, False]),
]

for case, exp in cases:
    init, tests = case[0], case[1:]
    p = ParkingSystem(*init)
    for test, e in zip(tests, exp[1:]):
        assert (
            g := p.addCar(test[0])
        ) == e, f"Failed case ({test},{init}) - expecting ({e}), got ({g})."

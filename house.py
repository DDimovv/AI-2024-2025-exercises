from searching_framework import Problem
from searching_framework.informed_search import astar_search


class Home(Problem):
    def __init__(self, initial, green, goal=None):
        super().__init__(initial)
        self.green = green

    def successor(self, state):
        successors = {}
        human = state[0]
        nhuman = state[0]
        house = state[1]
        direction = state[2]
        moves = ((0, 0), (0, 1), (0, 2), (1, 1), (2, 2), (-1, 1), (-2, 2))
        move_names = ("Stoj", "Gore 1", "Gore 2", "Gore-desno 1", "Gore-desno 2", "Gore-levo 1", "Gore-levo 2")
        human_x, human_y = nhuman
        house_x, house_y = house
        new_direction = direction
        if house_x + direction < 0 or house_x + direction > 4:
            new_direction = direction * (-1)
        house_x = house_x + new_direction
        new_house = (house_x, house_y)
        for move, move_name in zip(moves, move_names):
            if human_x + move[0] >= 0 and human_x + move[0] < 5 and human_y + move[1] >= 0 and human_y + move[1] < 9:
                new_coords = human_x + move[0], human_y + move[1]
                if new_coords in self.green or new_coords == new_house:
                    successors[move_name] = (tuple(new_coords), tuple(new_house), new_direction)

        return successors

    def actions(self, state):
        return self.successor(state).keys()

    def result(self, state, action):
        return self.successor(state)[action]

    def goal_test(self, state):
        return state[0] == state[1]

    def h(self, node):
        human = node.state[0]
        house = node.state[1]
        return abs(human[1] - house[1])/2


if __name__ == '__main__':
    human = tuple(map(int, input().split(",")))
    house = tuple(map(int, input().split(",")))
    allowed = [(1, 0), (2, 0), (3, 0), (1, 1), (2, 1), (0, 2), (2, 2), (4, 2), (1, 3), (3, 3), (4, 3), (0, 4), (2, 4),
               (2, 5), (3, 5), (0, 6), (2, 6), (1, 7), (3, 7)]
    helper = input()
    direction = -1
    if helper == "desno":
        direction = 1

    initial = (human, house, direction)
    home = Home(initial, allowed)
    result = astar_search(home)
    if result is not None:
        print(result.solution())
    else:
        print("No solution!")

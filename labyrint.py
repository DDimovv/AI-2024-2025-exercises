from searching_framework import *
from searching_framework.informed_search import astar_search


class Labyrinth(Problem):
    def __init__(self, initial, walls, house, n, goal=None):
        super().__init__(initial),
        self.walls = walls
        self.house = house
        self.n = n

    def successor(self, state):
        successors = {}
        moves = ((2, 0), (3, 0), (0, 1), (0, -1), (-1, 0))
        move_names = ("Desno 2", "Desno 3", "Gore", "Dolu", "Levo")
        human_x, human_y = state[0], state[1]
        for move, move_name in zip(moves, move_names):
            new_x = human_x + move[0]
            new_y = human_y + move[1]
            if 0 <= new_x < self.n and 0 <= new_y < self.n:
                new_coords = (new_x, new_y)
                if new_coords not in self.walls:
                    if move_name == "Desno 2":
                        if (new_x - 1, new_y) in self.walls:
                            continue

                    if move_name == "Desno 3":
                        if (new_x - 1, new_y) in self.walls or (new_x - 2, new_y) in self.walls:
                            continue


                    successors[move_name] = (tuple(new_coords))
        return successors

    def h(self, node):
        human_x, human_y = node.state[0], node.state[1]
        return abs((human_x - self.house[0]) + abs(human_y - self.house[1])) / 3

    def actions(self, state):
        return self.successor(state).keys()

    def result(self, state, action):
        return self.successor(state)[action]

    def goal_test(self, state):
        return state == self.house


if __name__ == '__main__':
    n = int(input())
    m = int(input())

    walls = tuple(tuple(map(int, input().split(","))) for _ in range(m))
    human = tuple(map(int, input().split(",")))
    house = tuple(map(int, input().split(",")))

    initial = human
    labyrinth = Labyrinth(initial, walls, house, n)
    result = astar_search(labyrinth)
    if result is not None:
        print(result.solution())
    else:
        print("No solution!")

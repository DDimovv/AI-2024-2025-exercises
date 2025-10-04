from searching_framework import *


class Snake(Problem):
    def __init__(self, initial, red_apples):
        super().__init__(initial, goal=None)
        self.red_apples = set(red_apples)
        self.directions = {"r": (1, 0), "d": (0, -1), "l": (-1, 0), "u": (0, 1)}

    def successor(self, state):
        successors = {}
        snake, current, green_apples = state
        directions_order = ["r", "d", "l", "u"]
        dir_idx = directions_order.index(current)
        moves = {"ProdolzhiPravo": 0, "SvrtiDesno": 1, "SvrtiLevo": -1}
        for action, move in moves.items():
            new_dir = directions_order[(dir_idx + move) % 4]
            dx, dy = self.directions[new_dir]
            new_head = (snake[-1][0] + dx, snake[-1][1] + dy)
            temp_snake = list(snake) # the only way i could find so that the snake doesnt assume that its tail is in the old spot
            if new_head not in green_apples:
                temp_snake.pop(0)
            if new_head in temp_snake or new_head in self.red_apples or not (
                    0 <= new_head[0] < 10 and 0 <= new_head[1] < 10):
                continue
            new_snake = list(snake)
            new_green_apples = set(green_apples)
            if new_head in new_green_apples:
                new_green_apples.remove(new_head)
                new_snake.append(new_head)
            else:
                new_snake.append(new_head)
                new_snake.pop(0)
            successors[action] = (tuple(new_snake), new_dir, tuple(new_green_apples))
        return successors

    def actions(self, state):
        return list(self.successor(state).keys())

    def result(self, state, action):
        return self.successor(state)[action]

    def goal_test(self, state):
        return len(state[2]) == 0


if __name__ == '__main__':
    n = int(input())
    green_apples = [tuple(map(int, input().split(','))) for _ in range(n)]
    m = int(input())
    red_apples = [tuple(map(int, input().split(','))) for _ in range(m)]
    initial_snake = ((0, 9), (0, 8), (0, 7))
    initial_direction = "d"
    initial_state = (initial_snake, initial_direction, tuple(green_apples))
    game = Snake(initial_state, red_apples)
    result = breadth_first_graph_search(game)
    print(result.solution() if result else "[]")

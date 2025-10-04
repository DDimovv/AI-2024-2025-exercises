from searching_framework import Problem, breadth_first_graph_search


def check_enemies(pos_ball, obstacles):
    for obstacle in obstacles:
        for i in [-1, 0, 1]:
            for j in [-1, 0, 1]:
                if pos_ball == (obstacle[0] + i, obstacle[1] + j):
                    return True
    return False


def is_in_boundaries(pos_ball, obstacles, dx, dy):
    new_pos = (pos_ball[0] + dx, pos_ball[1] + dy)
    return new_pos in obstacles or not (0 <= new_pos[0] < 8 and 0 <= new_pos[1] < 6)


def check_valid(state, obstacles):
    if state[0] in obstacles or state[1] in obstacles:
        return False
    if check_enemies(state[1], obstacles):
        return False
    return 0 <= state[0][0] < 8 and 0 <= state[0][1] < 6 and \
        0 <= state[1][0] < 8 and 0 <= state[1][1] < 6


class Football(Problem):
    def __init__(self, initial, obstacles, goal):
        super().__init__(initial, goal)
        self.obstacles = obstacles

    def successor(self, state):
        successors = {}
        pos_player, pos_ball = state

        directions = {
            "gore": (0, 1), "dolu": (0, -1), "desno": (1, 0), "gore-desno": (1, 1),
            "dolu-desno": (1, -1)
        }

        for action, (dx, dy) in directions.items():
            new_player = (pos_player[0] + dx, pos_player[1] + dy)
            new_ball = pos_ball
            is_ball_moved = False

            if new_player == pos_ball:
                if not is_in_boundaries(new_player, self.obstacles, dx, dy):
                    is_ball_moved = True
                    new_ball = (pos_ball[0] + dx, pos_ball[1] + dy)
                else:
                    continue

            new_state = (new_player, new_ball)
            if check_valid(new_state, self.obstacles):
                move_type = "Turni topka " if is_ball_moved else "Pomesti coveche "
                successors[move_type + action] = new_state

        return successors

    def actions(self, state):
        return list(self.successor(state).keys())

    def result(self, state, action):
        return self.successor(state)[action]

    def goal_test(self, state):
        return state[1] in self.goal


if __name__ == '__main__':
    goal = {(7, 2), (7, 3)}
    obstacles = {(3, 3), (5, 4)}
    pos_player = tuple(map(int, input().split(",")))
    pos_ball = tuple(map(int, input().split(",")))
    initial = (pos_player, pos_ball)
    game = Football(initial, obstacles, goal)
    solution = breadth_first_graph_search(game)
    print(solution.solution() if solution is not None else "No Solution!")

from constraint import *

def is_adjacent(tree):
    neighbors = []
    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        new_x, new_y = tree[0] + dx, tree[1] + dy
        if 0 <= new_x < 6 and 0 <= new_y < 6 and (new_x, new_y) != tree:
             neighbors.append((new_x, new_y))
    return neighbors

def col_constraint(*args):
    cols = col_constraint.col_limits
    for i in range(0,6):
        counter = 0
        for j in range(0,6):
            if (i,j) in args:
                counter += 1
        if counter != cols[i]:
            return False
        if cols[i] == 0 and counter > 0:
            return False
    return True

if __name__ == '__main__':
    problem = Problem(BacktrackingSolver())
    n = int(input())
    trees = tuple(tuple(map(int, input().split())) for _ in range(n))
    col_limits = tuple(map(int, input().split()))

    for tree in trees:
        domain = []
        for neighbor in is_adjacent(tree):
            if neighbor not in domain and neighbor not in trees:
                domain.append(neighbor)
        problem.addVariable(tree, domain)

    # Attach column limits to the function
    col_constraint.col_limits = col_limits
    problem.addConstraint(col_constraint, trees)
    problem.addConstraint(AllDifferentConstraint())

    solution = problem.getSolution()

    if solution:
        for tree in trees:
            tent = solution[tree]
            print(tent[0], tent[1])
    else:
        print("No solution!")

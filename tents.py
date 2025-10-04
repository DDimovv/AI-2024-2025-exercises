from constraint import *
from itertools import combinations

def get_direct_neighbors(pos, size=6):
    i, j = pos
    neighbors = []
    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        ni, nj = i + dx, j + dy
        if 0 <= ni < size and 0 <= nj < size:
            neighbors.append((ni, nj))
    return neighbors

def are_not_adjacent(*trees):
    for t1, t2 in combinations(trees, 2):
        if abs(t1[0] - t2[0]) <= 1 and abs(t1[1] - t2[1]) <= 1:
            return False
    return True

if __name__ == '__main__':
    problem = Problem(BacktrackingSolver())

    # ----------------------------------------------------
    # ---Prochitajte gi informaciite od vlezot
    n = int(input())
    trees = [tuple(map(int, input().split())) for _ in range(n)]

    # -----------------------------------------------------
    # ---Izberete promenlivi i domeni so koi bi sakale da rabotite-----


    for tree in trees:
        domain = []
        for neighbor in get_direct_neighbors(tree):
            if neighbor not in trees and neighbor not in domain:
                domain.append(neighbor)
        problem.addVariable(tree, domain)





    # -----------------------------------------------------
    # ---Potoa dodadete ogranichuvanjata-------------------


    problem.addConstraint(are_not_adjacent, trees)

    # -----------------------------------------------------
    # ---Potoa pobarajte reshenie--------------------------

    solution = problem.getSolution()
    # -----------------------------------------------------
    # ---Na kraj otpechatete gi poziciite na shatorite-----
    if solution:
            for tree in trees:
                pos = solution[tree]
                print(pos[0], pos[1])
    else:
        print("No solution")


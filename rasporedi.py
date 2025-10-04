from constraint import *


def time_constraint(marija, simona, petar, vreme):
    marija_s = [14, 15, 18]
    simona_s = [13, 14, 16, 19]
    petar_s = [12, 13, 16, 17, 18, 19]
    if simona==0 or vreme not in simona_s:
        return False
    if petar==1 and vreme not in petar_s:
        return False
    if marija==1 and vreme not in marija_s:
        return False
    return marija+petar>=1

if __name__ == '__main__':
    problem = Problem(BacktrackingSolver())

    # ---Dadeni se promenlivite, dodadete gi domenite-----
    problem.addVariable("Marija_prisustvo", [0, 1])
    problem.addVariable("Simona_prisustvo", [0, 1])
    problem.addVariable("Petar_prisustvo", [0, 1])
    problem.addVariable("vreme_sostanok", range(12,20))
    # ----------------------------------------------------

    # ---Tuka dodadete gi ogranichuvanjata----------------
    problem.addConstraint(time_constraint, ("Marija_prisustvo", "Simona_prisustvo", "Petar_prisustvo", "vreme_sostanok"))
    # ----------------------------------------------------

    [print(solution) for solution in problem.getSolutions()]

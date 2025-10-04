from constraint import *

def times(marija, simona, petar, vreme):
    marija_free_time = (14, 15, 18)
    simona_free_time = (13, 14, 16, 19)
    petar_free_time = (12, 13, 16, 17, 18, 19)
    if simona==0 or vreme not in simona_free_time:
        return False
    if vreme not in petar_free_time and petar==1:
        return False
    if vreme not in marija_free_time and marija ==1:
        return False
    return petar + marija >=1

if __name__ == '__main__':
    problem = Problem(BacktrackingSolver())

    # ---Dadeni se promenlivite, dodadete gi domenite-----
    problem.addVariable("Marija_prisustvo", (0,1))
    problem.addVariable("Simona_prisustvo", (0,1))
    problem.addVariable("Petar_prisustvo", (0,1))
    problem.addVariable("vreme_sostanok", range(12,20))
    # ----------------------------------------------------

    # ---Tuka dodadete gi ogranichuvanjata----------------
    problem.addConstraint(times, ("Marija_prisustvo", "Simona_prisustvo", "Petar_prisustvo", "vreme_sostanok"))
    # ----------------------------------------------------

    [print(solution) for solution in problem.getSolutions()]
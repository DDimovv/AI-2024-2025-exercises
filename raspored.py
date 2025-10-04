from constraint import *


def different_time_constraint(l1, l2):
    time1 = l1.split("_")
    time2 = l2.split("_")
    if time1[0] == time2[0] and abs(int(time1[1]) - int(time2[1]))<2:
        return False
    return True

def ml_constraint(l1, l2):
    time1 = l1.split("_")
    time2 = l2.split("_")
    if time1[1] == time2[1]:
        return False
    return True

if __name__ == '__main__':
    problem = Problem(BacktrackingSolver())
    casovi_AI = input()
    casovi_ML = input()
    casovi_R = input()
    casovi_BI = input()

    AI_predavanja_domain = ["Mon_11", "Mon_12", "Wed_11", "Wed_12", "Fri_11", "Fri_12"]
    ML_predavanja_domain = ["Mon_12", "Mon_13", "Mon_15", "Wed_12", "Wed_13", "Wed_15", "Fri_11", "Fri_12", "Fri_15"]
    R_predavanja_domain = ["Mon_10", "Mon_11", "Mon_12", "Mon_13", "Mon_14", "Mon_15", "Wed_10", "Wed_11", "Wed_12",
                           "Wed_13", "Wed_14", "Wed_15", "Fri_10", "Fri_11", "Fri_12", "Fri_13", "Fri_14", "Fri_15"]
    BI_predavanja_domain = ["Mon_10", "Mon_11", "Wed_10", "Wed_11", "Fri_10", "Fri_11"]

    AI_vezbi_domain = ["Tue_10", "Tue_11", "Tue_12", "Tue_13", "Thu_10", "Thu_11", "Thu_12", "Thu_13"]
    ML_vezbi_domain = ["Tue_11", "Tue_13", "Tue_14", "Thu_11", "Thu_13", "Thu_14"]
    BI_vezbi_domain = ["Tue_10", "Tue_11", "Thu_10", "Thu_11"]

    # ---Tuka dodadete gi promenlivite--------------------
    vars_AI = []
    for i in range(1, int(casovi_AI) + 1):
        vars_AI.append(f"AI_cas_{i}")

    vars_ML = []
    for i in range(1, int(casovi_ML) + 1):
        vars_ML.append(f"ML_cas_{i}")

    vars_R = []
    for i in range(1, int(casovi_R) + 1):
        vars_R.append(f"R_cas_{i}")

    vars_BI = []
    for i in range(1, int(casovi_BI) + 1):
        vars_BI.append(f"BI_cas_{i}")
    #print(vars_AI, vars_BI, vars_R, vars_ML)

    problem.addVariables(vars_AI, AI_predavanja_domain)
    problem.addVariables(vars_ML, ML_predavanja_domain)
    problem.addVariables(vars_R, R_predavanja_domain)
    problem.addVariables(vars_BI, BI_predavanja_domain)

    problem.addVariable("AI_vezbi", AI_vezbi_domain)
    problem.addVariable("ML_vezbi", ML_vezbi_domain)
    problem.addVariable("BI_vezbi", BI_vezbi_domain)

    # ---Tuka dodadete gi ogranichuvanjata----------------
    all_vars = vars_AI + vars_ML + vars_R + vars_BI + ["ML_vezbi", "BI_vezbi", "AI_vezbi"]

    for var1 in all_vars:
        for var2 in all_vars:
            if var1 != var2:
                problem.addConstraint(different_time_constraint, (var1, var2))

    for var1 in vars_ML + ["ML_vezbi"]:
        for var2 in vars_ML + ["ML_vezbi"]:
            if var1 != var2:
                problem.addConstraint(ml_constraint, (var1, var2))
    # ----------------------------------------------------
    solution = problem.getSolution()

    print(solution)

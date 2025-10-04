from constraint import *

if __name__ == '__main__':
    num = int(input())

    papers = dict()

    paper_info = input()
    while paper_info != 'end':
        title, topic = paper_info.split(' ')
        papers[title] = topic
        paper_info = input()

    # Tuka definirajte gi promenlivite
    ...
    variables = [f"{key} ({val})" for key, val in papers.items()]
    domain = [f'T{i + 1}' for i in range(num)]

    problem = Problem(BacktrackingSolver())

    dic_by_oblast={}
    for key in variables:
        oblast = key[-4:-2]
        if dic_by_oblast.__contains__(oblast):
            dic_by_oblast[oblast].append(key)
        else:
            dic_by_oblast[oblast] = []
            dic_by_oblast[oblast].append(key)

    for key, value in dic_by_oblast.items():
        print(key, value)
        if len(value) <= 4:
            problem.addConstraint(AllEqualConstraint(), value)

    



    # Dokolku vi e potrebno moze da go promenite delot za dodavanje na promenlivite
    problem.addVariables(variables, domain)

    # Tuka dodadete gi ogranichuvanjata
    ...

    result = problem.getSolution()

    # Tuka dodadete go kodot za pechatenje
    ...

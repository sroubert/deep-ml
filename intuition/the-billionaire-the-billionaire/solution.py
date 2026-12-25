def typical_person(salaries):
    salaries = sorted(salaries)
    people = len(salaries)

    if people % 2 != 0:
        return salaries[people // 2]
    else:
        return (salaries[people // 2 - 1] + salaries[people // 2]) / 2
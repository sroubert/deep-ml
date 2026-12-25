def spread(values):
    # values: a list of numbers
    # return how spread out they are (0 if all the same)
    avg = sum(values) / len(values)

    for ind in range(len(values)):
        values[ind] = (values[ind] - avg)**2

    return (sum(values) / len(values))**0.5

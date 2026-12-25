def final_grade(scores, weights):
    # scores: one per piece of work, e.g. [80, 90, 70]
    # weights: how much each one counts, e.g. [20, 30, 50]
    # return one final grade
    total_weights = sum(weights)
    result = 0

    for score, weight in zip(scores, weights):
        result += weight*score
    
    return result / total_weights

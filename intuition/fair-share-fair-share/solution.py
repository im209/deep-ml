def typical(values):
    # values: a list of numbers
    # return one number that stands for the whole list
    rating=0
    for i in values:
        rating+=i

    mean=1/len(values) * rating


    return mean

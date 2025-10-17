def find_outlies(integers):
    array = integers [:3]
    odd = 0
    for i in array:
        if i % 2 == 0:
            odd += 1
        if odd >= 2:

            for i in  integers:
                if i % 2 != 2:
                    return i
    else:
            for i in  integers:
                if i % 2 == 0:
                    return i



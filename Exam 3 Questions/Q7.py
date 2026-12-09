def getResult(mySentence):
    count = 0
    for each in mySentence:
        if each in [a, e, i, o, u, A, E, I, O, U]:
            count += 1
    return count
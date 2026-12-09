def getResult(pythonClass, englishClass):
    return pythonClass & englishClass

main()
    one = [2, 3, 4, 5, 6]
    two = [3, 4, 6, 7, 8]
    both = getResult(one, two)
    print(both)
def calc(a, b, c):
    a = a + b
# a = 1 + 2
# a = 3
 
    b = a – b - c
# b = 3 - 2 - 3
# b = (-2)
 
    c = a + b - 1
# c = 3 + (-2) - 3
# c = (-2)
 
    return a, b, c
# return 3, (-2), (-2)
 
def main():
    a = 1
    b = 2
    c = 3
    a, c, b = calc(a, b, c)

# 3, -2, -2               
# NOTE ^ assignment order at last line of main(): c = calc(b) and b = calc(c), but both are -2.
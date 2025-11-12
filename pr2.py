import math

absL = lambda a, b: math.sqrt(a*a + b*b)
resLambda = absL(3, 4)

def absF(a, b):
    return math.sqrt(a*a + b*b)

resFunc = absF(3,4)

print("resLambda = ", resLambda)
print("resFunc = ", resFunc)
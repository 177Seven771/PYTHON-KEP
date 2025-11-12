import random

T = (lambda x: x*2,
     lambda x: x*3,
     lambda x: x*4)

for t in T:
    print(t('Hello!'))
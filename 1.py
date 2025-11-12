import math

def func_def(x, a, b):
    numerator = math.log(a * x + 2)
    denominator = math.sin(x) - 2 * b
    term1 = numerator / denominator
    term2 = math.exp(-a * 0.3 * math.fabs(x))
    return term1 + term2

func_lambda = lambda x, a, b: (math.log(a * x + 2) / (math.sin(x) - 2 * b)) + math.exp(-a * 0.3 * math.fabs(x))

a = 2.0
b = 1.0
x_start = 1.0
x_end = 2.0
step = 0.2

print("--- Завдання 1: Табуляція функції (Варіант 20) ---")
print(f"Параметри: a={a}, b={b}")
print(f"Проміжок: [{x_start}, {x_end}] з кроком {step}\n")

print("---------------------------------------------------------------")
print("|   x   |   Результат (def)    |   Результат (lambda)  |")
print("---------------------------------------------------------------")

x = x_start
while x <= x_end + (step / 2):
    
    res_def = func_def(x, a, b)
    res_def_str = f"{res_def:20.5f}"

    res_lambda = func_lambda(x, a, b)
    res_lambda_str = f"{res_lambda:20.5f}"
        
    print(f"| {x:5.2f} | {res_def_str} | {res_lambda_str} |")
    x += step

print("---------------------------------------------------------------\n")
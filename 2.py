import math

def recursive_sum(x, k):
    if k == 0:
        return 0
    
    numerator = math.pow(-1, k) * math.pow(x, 3 * k - 2)
    denominator = math.factorial(k + 1)
    term = numerator / denominator
    
    return term + recursive_sum(x, k - 1)

x_val = 2.0
n_val = 5

print("--- Завдання 2: Рекурсивне обчислення суми (Варіант 20) ---")
print(f"Обчислення для x = {x_val} та k = 1...{n_val}")

result = recursive_sum(x_val, n_val)
print(f"Результат (сума ряду): {result}\n")
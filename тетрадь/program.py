import math
import matplotlib.pyplot as plt
import tkinter as tk

# Задание 1 
def f(b, n, a):
    sum1 = 0
    for j in range(1, n + 1):
        for c in range(1, b + 1):
            sum1 += (34 * j + 41) ** 4 - 93 * (c + 79 + c ** 3) ** 5
    multiply = 1
    for k in range(1, a + 1):
        sum2 = 0
        for c in range(1, b + 1):
            sum2 += 22 * (c - 8) ** 5 - k ** 4
        multiply *= sum2
    return sum1 - multiply



b = 2
n = 2
a = 6
result = f(b, n, a)
print(result)

# Задание 2
def a(x):
    if x < 13:
        return x ** 5
    if 13 <= x < 87:
        return x ** 7 - 1 - (math.floor(x) ** 3) / 54
    if x >= 87:
        return math.ceil(x) ** 3 

value = 14
result = a(value)
print(result)

# Задание 3
def b(n):
    if n == 0:
        return 3
    funcy = b(n - 1)
    return math.sin(funcy) - (1 / 16) * (funcy ** 3)
n = 8
result = b(n)
print(result)

# Задание 4
def euclidean(y, z):
    sum_squared = sum((yi - zi) ** 2 for yi, zi in zip(y, z))
    return math.sqrt(sum_squared)

y_vector = [1, 0.5, 1]
z_vector = [0.5, 2, 1]
result_euclidean = euclidean(y_vector, z_vector)
print(result_euclidean)

# Задание 5

def manhattan(y, z):
    return sum(abs(yi - zi) for yi, zi in zip(y, z))
result_manhattan = manhattan(y_vector, z_vector)
print(result_manhattan)

# Задание 6
def chebyshev(y, z):
    maximum = 0
    for yi, zi in zip(y, z):
        diff = abs(yi - zi)
        if diff > maximum:
            maximum = diff
    return maximum
result_chebyshev = chebyshev(y_vector, z_vector)
print(result_chebyshev)

# Задание 7 

def euclidean_squared(y, z):
    return sum((yi - zi) ** 2 for yi, zi in zip(y, z))

result_euclidean_squared = euclidean_squared(y_vector, z_vector)
print(result_euclidean_squared)

# Задание 8
def minkowski(y, z, h):
    total = sum(abs(yi - zi) ** h for yi, zi in zip(y, z))
    return total ** (1 / h)
print(minkowski(y_vector, z_vector, 5))

# Задание 9
def visualize(distance_metrics, y, z, move=1):
    moved_z = [i + move for i in z]
    distance_differences = []

    for distance in distance_metrics:
        distance_before_move = distance(y, z)
        distance_after_move = distance(y, moved_z)
        distance_difference = distance_after_move - distance_before_move
        distance_differences.append(distance_difference)

    x = range(0, len(distance_differences))
    figure, axis = plt.subplots()
    axis.bar(x, distance_differences)
    axis.set_xticks(x, labels=[f'd_{i + 1}' for i in x])
    plt.show()

distance_metrics = [
    euclidean,
    manhattan,
    chebyshev,
    euclidean_squared,
    lambda y, z: minkowski(y, z, h=5)
]

print("move = 1:")
visualize(distance_metrics, y_vector, z_vector, move=1)

print("move = 0.01:")
visualize(distance_metrics, y_vector, z_vector, move=0.01)

print("move = 1.5:")
visualize(distance_metrics, y_vector, z_vector, move=1.5)

# Задание 10

def levenshtein(a, b, i, j):
    if i == 0 or j == 0:
        return max(i, j)
    if a[i - 1] == b[j - 1]:
        return levenshtein(a, b, i - 1, j - 1)
    return 1 + min(
        levenshtein(a, b, i, j - 1),
        levenshtein(a, b, i - 1, j),
        levenshtein(a, b, i - 1, j - 1)
    )

def calculate_distance(str1, str2):
    return levenshtein(str1, str2, len(str1), len(str2))

string_pairs = [
    "Hello, world!", "Goodbye, world!",
    "Hello, world!", "Bye, world!",
    "I love Python", "I like Python",
    "(100101)", "(100011)"
]

# Разбиваем список на пары
for i in range(0, len(string_pairs), 2):
    s1 = string_pairs[i]
    s2 = string_pairs[i + 1]
    distance = calculate_distance(s1, s2)
    print(f"Расстояние между '{s1}' и '{s2}': {distance}")

print("\n" + "="*50 + "\n")

# Задания 11-12

# Быстрое умножение (алгоритм русского крестьянского умножения)
def fast_mul(x, y):
    res = 0
    while x > 0:
        if x % 2 != 0:
            res += y
        x //= 2
        y *= 2
    return res

print(f"fast_mul(41, 18) = {fast_mul(41, 18)}")
print(f"Проверка: 41 * 18 = {41 * 18}\n")

# Быстрое возведение в степень (бинарное возведение в степень)
def fast_pow(x, n):
    res = 1
    while n > 0:
        if n % 2 != 0:
            res *= x
        n //= 2
        x *= x
    return res

print(f"fast_pow(20, 5) = {fast_pow(20, 5)}")
print(f"Проверка: 20 ** 5 = {20 ** 5}")


# Задание 13



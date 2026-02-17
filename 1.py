import sys
import math

# Создадим свой модуль с функциями
class MathOperations:
    def sin(self, x):
        return math.sin(x)
    
    def cos(self, x):
        return math.cos(x)
    
    def sqrt(self, x):
        return math.sqrt(x)
    
    def add(self, a, b):
        return a + b

math_operations = MathOperations()

# 1. Разбить формулу на переменные – обращение через точку
print("=== СПОСОБ 1: ЧЕРЕЗ ТОЧКУ С ПЕРЕМЕННЫМИ ===")
# Формула: sin(30°) + cos(60°) * sqrt(16)
# Разбиваем на части
sin_val = math_operations.sin(math.radians(30))  # Синус 30 градусов
cos_val = math_operations.cos(math.radians(60))  # Косинус 60 градусов
sqrt_val = math_operations.sqrt(16)              # Корень из 16

# Собираем результат
result1 = math_operations.add(sin_val, math_operations.add(cos_val * sqrt_val, 0))
print(f"sin(30°) = {sin_val:.3f}")
print(f"cos(60°) = {cos_val:.3f}")
print(f"sqrt(16) = {sqrt_val:.3f}")
print(f"Результат: {result1:.3f}")


VERSION = "1.0.0"
def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    if b == 0:
        return "Ошибка: деление на 0"
    return a / b

print("Калькулятор")
a = float(input("Введите число: "))
b = float(input("Введите число: "))

print("Сложение:", add(a, b))
print("Вычитание:", sub(a, b))
print("Умножение:", mul(a, b))
print("Деление:", div(a, b))



VERSION = "1.0.0"
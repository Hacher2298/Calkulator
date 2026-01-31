print("Вы включили калькулятор!")
print("Калькулятор в работе.")

try:
    a = (input("Введите 1 число: "))
    fun = input()
    g = float(input("Введите 2 число: "))
except ValueError:
    print("Некорректный ввод")
    exit()

if fun == "+":
    result = a + g
elif fun == "-":
    result = a - g
elif fun == "*":
    result = a * g
elif fun == "/":
    result = a / g
elif fun == "%":
    result = a * g / 100 
elif fun == "**":
    result = a ** g
else:
    print("Неизвестная функция!")
    exit()

try:
    precision = int(input("Введите количество знаков после запятой: "))
    if precision < 0:
        print("Количество знаков не может быть отрицательным.")
        print(result)
    else:
        rounded_result = round(result, precision)
        print(rounded_result)
except ValueError:
    print("Некорректный ввод. Вывод без округления.")
    print(result)
    print(int(result))

print("Вот ваш результат работы!")

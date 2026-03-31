print("Калькулятор личного бюджета")

# Ввод дохода
income = float(input("Введите ваш месячный доход: "))

# Ввод расходов
food = float(input("Расходы на еду: "))
housing = float(input("Расходы на жильё: "))
transport = float(input("Расходы на транспорт: "))
entertainment = float(input("Расходы на развлечения: "))

# Подсчёт
total_expenses = food + housing + transport + entertainment
money_left = income - total_expenses

# Вывод результата
print("\n--- Результат ---")
print("Общие расходы:", total_expenses)
print("Осталось денег:", money_left)

# Совет в зависимости от остатка
if money_left > 0:
    print("Вы откладываете деньги 👍")
elif money_left == 0:
    print("Ваш бюджет сбалансирован")
else:
    print("Вы тратите больше чем зарабатываете ⚠️")

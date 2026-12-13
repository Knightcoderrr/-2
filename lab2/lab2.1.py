money_capital = 20000  # Подушка безопасности
salary = 5000  # Ежемесячная зарплата
spend = 6000  # Траты за первый месяц
increase = 0.05  # Ежемесячный рост цен

months = 0   # счетчик месяцев
capital = money_capital # текущие накопления
while capital + salary >= spend:
    # сколько денег останется от подушки после этого месяца
    # из трат вычитаем зарплату
    capital = capital - (spend - salary)

    # прошел один месяц
    months = months + 1

    # в следующем месяце цены вырастут на 5%
    spend = spend + (spend * increase)


print("Количество месяцев, которое можно протянуть без долгов:",months)

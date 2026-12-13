salary = 5000  # Ежемесячная зарплата
spend = 6000  # Траты за первый месяц
months = 10  # Количество месяцев, которое планируется протянуть без долгов
increase = 0.03  # Ежемесячный рост цен

total_capital_needed = 0  # накопление итоговой суммы подушки
count = 0  # счетчик пройденных месяцев

while count < months:

    if spend > salary:
        # если траты больше, находим, сколько не хватает
        deficit = spend - salary
        # прибавляем эту нехватку к общей сумме подушки
        total_capital_needed = total_capital_needed + deficit

    # увеличение трат на 3% для следующего месяца
    spend = spend + (spend * increase)

    # прошел месяц, добавляем 1
    count = count + 1

# прибавил 0.5 для округления
money_capital = int(total_capital_needed + 0.5)

print(f"Подушка безопасности, чтобы протянуть {months} месяцев без долгов: {money_capital}")

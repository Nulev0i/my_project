squares = [x ** 3 for x in range(1, 11)]
squares = [x ** 3 for x in range(1, 11)]
squares = [x ** 3 for x in range(1, 11)]
squares = [x ** 3 for x in range(1, 11)]
print(squares)

evens = [x for x in range(1, 20) if x % 2 == 0]
print(evens)

words = ["python", "Java", "c++", "Rust", "go"]

result = [w.upper() for w in words if len(w) > 3]
print(result)



class Countdown:
    def __init__(self, n):
        self.current = n

    def __iter__(self):
        return self

    def __next__(self):
        if self.current < 1:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value


[print(x, end=" ") for x in Countdown(5)]

def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        yield a                   # отдаём текущее число
        a, b = b, a + b           # сдвигаем пару дальше

[print(num) for num in fibonacci(5)]


from decimal import Decimal, ROUND_HALF_UP

def deposit_calculator():
    p = Decimal(input("Начальная сумма (руб.): "))
    r = Decimal(input("Годовая ставка (%): "))
    t = Decimal(input("Срок (лет): "))

    monthly_rate = r / (Decimal(12) * Decimal(100))
    total = p * (Decimal(1) + monthly_rate) ** (Decimal(12) * t)
    total = total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

    profit = total - p

    print(f"Итоговая сумма: {total} руб.")
    print(f"Прибыль: {profit} руб.")

deposit_calculator()
# Начальная сумма (руб.): 100000
# Годовая ставка (%): 7.5
# Срок (лет): 3


from fractions import Fraction

a = Fraction(3, 4)
b = Fraction(5, 6)

print(f"{a} + {b} = {a + b}")
print(f"{a} - {b} = {a - b}")
print(f"{a} * {b} = {a * b}")
print(f"{a} / {b} = {a / b}")

from datetime import datetime, date, time

now = datetime.now()
now = now.replace(microsecond=0)

print("Дата и время:", now)
print("Только дата:", now.date())
print("Только время:", now.time())

from datetime import date

birthday = date(2005, 11, 5)
today = date.today()

days_lived = (today - birthday).days

next_birthday = birthday.replace(year=today.year)
if next_birthday < today:
    next_birthday = birthday.replace(year=today.year + 1)

days_left = (next_birthday - today).days

print(f"Дней с рождения: {days_lived}")
print(f"Дней до следующего дня рождения: {days_left}")


from datetime import datetime

MONTHS = ["января", "февраля", "марта", "апреля", "мая", "июня",
          "июля", "августа", "сентября", "октября", "ноября", "декабря"]

def format_date(dt):
    return (f"Сегодня {dt.day} {MONTHS[dt.month - 1]} {dt.year} года, "
            f"время: {dt.strftime('%H:%M')}")

print(format_date(datetime(2026, 12, 3, 8, 30)))


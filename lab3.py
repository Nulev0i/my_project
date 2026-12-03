squares = [x ** 2 for x in range(1, 11)]
print(squares)

evens = [x for x in range(1, 20) if x % 2 == 0]
print(evens)

words = ["python", "Java", "c++", "Rust", "go"]

result = []
for w in words:
    if len(w) > 3:
        result.append(w.upper())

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


for x in Countdown(5):
    print(x, end=" ")

def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        yield a                   # отдаём текущее число
        a, b = b, a + b           # сдвигаем пару дальше


for num in fibonacci(5):
    print(num)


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


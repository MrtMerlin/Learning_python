c = 100
a,b = 0, 1

fibonacci_numbers_1 = []

for _ in range(c):
        if a < 101:
            fibonacci_numbers_1.append(str(a))
            a, b = b, a+b
print(fibonacci_numbers_1)

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

# Example usage
fibonacci_numbers_3 = []


for i in range(100):
    fibonacci_numbers_3.append(str(fibonacci(i)))

print(' '.join(fibonacci_numbers_3))

fibonacci_numbers_4 = []

for i in range(c):
    fibonacci_numbers_4.append(str(fibonacci(a)))
    a, b = b, a + b

print(' '.join(fibonacci_numbers_4))
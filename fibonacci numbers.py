def fibonacci(n):
    a, b = 0, 1
    print("Fibonacci sequence:")
    for _ in range(n):
        print(a, end=" ")
        a, b = b, a + b

# Get number of terms from user
num_terms = int(input("Enter the number of Fibonacci terms to generate: "))
fibonacci(num_terms)

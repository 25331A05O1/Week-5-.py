def fib(n):
    if n <= 1:
        return n
    return fib(n-1) + fib(n-2)
n = int(input("Enter limit: "))
a, b = 0, 1
for i in range(n):
    print(a, end=" ")
    a, b = b, a+b
print("\nUsing Recursion:")
for i in range(n):
    print(fib(i), end=" ")
print("\n25331A05O1")

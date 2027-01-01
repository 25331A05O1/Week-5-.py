def fact(n):
    if n == 0 or n == 1:
        return 1
    return n * fact(n-1)
n = int(input("Enter number: "))
f = 1
for i in range(1, n+1):
    f = f * i
print("Using Iteration:", f)
print("Using Recursion:", fact(n))
print("25331A05O1")

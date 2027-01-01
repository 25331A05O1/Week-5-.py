def prime(n, i=2):
    if n <= 1:
        return False
    if i == n:
        return True
    if n % i == 0:
        return False
    return prime(n, i+1)
n = int(input("Enter number: "))
if prime(n):
    print("Prime")
else:
    print("Not Prime")
print("25331A05O1")

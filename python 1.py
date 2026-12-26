n = int(input("Enter a number: "))
fact = 1

for i in range(1, n + 1):
    fact = fact * i

print("Number =", n)
print("Factorial =", fact)

if n == 0:
    print("0 factorial is 1")
else:
    print("Calculation completed")

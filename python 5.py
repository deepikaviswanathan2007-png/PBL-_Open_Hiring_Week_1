n = int(input("Enter a number: "))
reverse = 0

for i in range(len(str(n))):
    digit = n % 10
    reverse = reverse * 10 + digit
    n //= 10

print("Reversed number:", reverse)
print("Reverse operation completed")

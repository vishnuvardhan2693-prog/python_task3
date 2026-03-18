# 11. Print 1 to 20
i = 1
while i <= 20:
    print(i)
    i += 1

# 12. Factorial
n = int(input("Enter number: "))
fact = 1
i = 1
while i <= n:
    fact *= i
    i += 1
print("Factorial:", fact)

# 13. Reverse a number
num = int(input("Enter number: "))
rev = 0
while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num //= 10
print("Reversed:", rev)

# 14. Count digits
num = int(input("Enter number: "))
count = 0
while num > 0:
    num //= 10
    count += 1
print("Digits:", count)

# 15. Keep asking until "stop"
while True:
    user = input("Enter something: ")
    if user.lower() == "stop":
        break

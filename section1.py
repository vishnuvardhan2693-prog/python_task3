# 1. Print numbers from 1 to 50
for i in range(1, 51):
    print(i)

# 2. Print even numbers from 1 to 100
for i in range(2, 101, 2):
    print(i)

# 3. Print odd numbers from 1 to 100
for i in range(1, 101, 2):
    print(i)

# 4. Multiplication table of 7
for i in range(1, 11):
    print(f"7 x {i} = {7*i}")

# 5. Sum of numbers from 1 to 100
total = 0
for i in range(1, 101):
    total += i
print("Sum:", total)

# 6. Reverse from 50 to 1
for i in range(50, 0, -1):
    print(i)

# 7. Count numbers divisible by 3 (1–100)
count = 0
for i in range(1, 101):
    if i % 3 == 0:
        count += 1
print("Count:", count)

# 8. Squares from 1 to 10
for i in range(1, 11):
    print(i*i)

# 9. Cubes of first 10 numbers
for i in range(1, 11):
    print(i**3)

# 10. Input n, print 1 to n
n = int(input("Enter n: "))
for i in range(1, n+1):
    print(i)

# 16. *
for i in range(1, 5):
    print("*" * i)

# 17. 1, 12, 123...
for i in range(1, 5):
    for j in range(1, i+1):
        print(j, end="")
    print()

# 18. Multiplication tables 1 to 5
for i in range(1, 6):
    for j in range(1, 11):
        print(f"{i}x{j}={i*j}", end="  ")
    print()

# 19. A B C pattern
for i in range(3):
    for ch in ['A', 'B', 'C']:
        print(ch, end=" ")
    print()

# 20. 1 to 9 grid
num = 1
for i in range(3):
    for j in range(3):
        print(num, end=" ")
        num += 1
    print()

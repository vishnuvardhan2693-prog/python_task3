lst = []
# 36. Append 3 elements
lst.append(10)
lst.append(20)
lst.append(30)
print(lst)

# 37. Insert at index
lst.insert(1, 15)
print(lst)

# 38. Remove element
lst.remove(20)
print(lst)

# 39. Reverse without reverse()
rev = []
for i in range(len(lst)-1, -1, -1):
    rev.append(lst[i])
print("Reversed:", rev)

# 40. Sort without sort()
for i in range(len(lst)):
    for j in range(i+1, len(lst)):
        if lst[i] > lst[j]:
            lst[i], lst[j] = lst[j], lst[i]
print("Sorted:", lst)
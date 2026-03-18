# 21. Count characters
s = input("Enter string: ")
print("Length:", len(s))

# 22. Count vowels
vowels = "aeiouAEIOU"
count = 0
for ch in s:
    if ch in vowels:
        count += 1
print("Vowels:", count)

# 23. Count consonants
count = 0
for ch in s:
    if ch.isalpha() and ch not in vowels:
        count += 1
print("Consonants:", count)

# 24. Reverse string
rev = ""
for ch in s:
    rev = ch + rev
print("Reverse:", rev)

# 25. Palindrome
if s == s[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")

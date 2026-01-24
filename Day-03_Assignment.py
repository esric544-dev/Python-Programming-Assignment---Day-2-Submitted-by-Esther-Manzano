Day-03_Assignment.py
NOTE - WAP - Write a program


-  WAP that takes user’s name and PAN Card number as input. Validate the information using is X function and print the details.

- WAP that accepts a string from user and redisplays the same string after removing vowels from it.

- WAP that finds whether a given character is present in a string or not. In case it is present it prints the index at which it is present. Do not use built-in find functions to search the character.

- WAP that counts the occurrences of a character in a string. Do not use built-in count function.

- WAP to reverse a string
- WAP to parse an email id to print from which email serve it was send and when.




# K21 Academy Python Assignment Solutions - Copy to Colab
# Esther Manzano - Day 3
# 1. PAN Card & Name Validation
name = input("Enter your name: ")
pan = input("Enter PAN Card number: ")

def is_pan_valid(pan):
    """Validate PAN: 5 letters + 4 digits + 1 letter"""
    return (len(pan) == 10 and
            pan[:5].isalpha() and
            pan[5:9].isdigit() and
            pan[9].isalpha())

valid = is_pan_valid(pan)
print(f"Name: {name}")
print(f"PAN: {pan}")
print(f"Valid: {'Yes' if valid else 'No'}")

# 2. Remove Vowels from String
s = input("Enter a string: ")
vowels = 'aeiouAEIOU'
result = ''.join(char for char in s if char not in vowels)
print(f"Original: {s}")
print(f"No vowels: {result}")

# 3. Find Character Position (No built-in find)
s = input("Enter string to search: ")
char = input("Enter character to find: ")

def find_char_pos(text, target):
    for i, c in enumerate(text):
        if c.lower() == target.lower():
            return i
    return -1

pos = find_char_pos(s, char)
if pos != -1:
    print(f"'{char}' found at index {pos}")
else:
    print(f"'{char}' not found")

# 4. Count Character Occurrences (No built-in count)
s = input("Enter string: ")
char = input("Enter character to count: ")

def count_char(text, target):
    return sum(1 for c in text if c.lower() == target.lower())

count = count_char(s, char)
print(f"'{char}' appears {count} times")

# 5. Reverse a String
s = input("Enter string to reverse: ")
reversed_s = s[::-1]
print(f"Original: {s}")
print(f"Reversed: {reversed_s}")

# 6. Parse Email ID (Service + Domain)
import re

email = input("Enter email address: ")
if '@' in email:
    # Extract service (before first dot after @)
    domain_match = re.search(r'@([^.]+)', email)
    if domain_match:
        service = domain_match.group(1)
        print(f"Email: {email}")
        print(f"Service: {service}")
    else:
        print("Invalid email format")
else:
    print("Invalid email - no @ symbol")


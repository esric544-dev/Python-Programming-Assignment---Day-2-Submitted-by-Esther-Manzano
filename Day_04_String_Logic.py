ASSIGNMENT Day_04_String_Logic.py
## ASSIGNMENT
---

- Write a Program (WAP) to find whether the given number is even or odd.
- WAP to enter any character. If the entered character is in lowercase then convert it into uppercase and if it is an uppercase character, then convert it into lowercase.
- WAP to find whether a given year is a leap year or not.
- WAP that input two numbers and check whether two numbers are equal or not.


Esther D. Manzano Day_4_Assignment.ipynb

1.
Write a Program (WAP) to find whether the given number is even or odd. 1. Even or Odd
This program uses the modulus operator %. If a number divided by 2 has a remainder of 0, it is even.

num = int(input("Enter a number: "))

if num % 2 == 0:
    print("The number is Even.")
else:
    print("The number is Odd.")

2. WAP to enter any character. If the entered character is in lowercase then convert it into uppercase and if it is an uppercase character, then convert it into lowercase. Swap Case (Uppercase to Lowercase and vice versa)
We use the string methods .islower() and .isupper() to check the case, and .upper() and .lower() to convert them.



char = input("Enter a single character: ")

if char.islower():
    print("Converted character:", char.upper())
elif char.isupper():
    print("Converted character:", char.lower())
else:
    print("The character is not a letter.")

3. WAP to find whether a given year is a leap year or not. Leap Year Check
A year is a leap year if it is divisible by 4, but centuries (divisible by 100) are only leap years if they are also divisible by 400.

year = int(input("Enter a year: "))

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f"{year} is a Leap Year.")
else:
    print(f"{year} is not a Leap Year.")

4. WAP that input two numbers and check whether two numbers are equal or not. Check Equality of Two Numbers
This uses the equality operator ==.

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

if num1 == num2:
    print("The two numbers are equal.")
else:
    print("The two numbers are not equal.")

Summary Table of Operators UsedOperator/MethodPurpose%Returns the remainder (Modulus)==Compares if two values are equal!=Compares if two values are NOT equal.upper() / .lower()Changes the case of a string

Building a menu-driven program is a great way to practice using while loops and if-elif-else logic. It keeps the program running until you decide to quit, allowing you to test all your assignments at once.

Here is how you can combine all four tasks into one script:

while True:
    print("\n--- PYTHON ASSIGNMENT MENU ---")
    print("1. Check Even or Odd")
    print("2. Swap Character Case")
    print("3. Check Leap Year")
    print("4. Check if Two Numbers are Equal")
    print("5. Exit")

    choice = input("\nEnter your choice (1-5): ")

    if choice == '1':
        num = int(input("Enter a number: "))
        if num % 2 == 0:
            print("Result: Even")
        else:
            print("Result: Odd")

    elif choice == '2':
        char = input("Enter a character: ")
        if char.islower():
            print("Result:", char.upper())
        elif char.isupper():
            print("Result:", char.lower())
        else:
            print("Not a letter!")

    elif choice == '3':
        year = int(input("Enter a year: "))
        if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
            print(f"Result: {year} is a Leap Year")
        else:
            print(f"Result: {year} is not a Leap Year")

    elif choice == '4':
        n1 = float(input("Enter first number: "))
        n2 = float(input("Enter second number: "))
        if n1 == n2:
            print("Result: They are equal")
        else:
            print("Result: They are not equal")

    elif choice == '5':
        print("Exiting... Goodbye!")
        break  # This stops the while loop

    else:
        print("Invalid choice! Please try again.")

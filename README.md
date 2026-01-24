# Python-Programming-Assignment---Day-2-Submitted-by-Esther-Manzano

### **Assignment**

- WAP to calculate area of triangle using Heron’s formula.
- WAP to convert a floating point number into corresponding integer.
- WAP to convert an integer into corresponding floating point number.
- WAP to calculate number of seconds in a day.
- WAP to convert degree Fahrenheit into degree Celsius.
- WAP to take two numbers as input and swap their values without using a third variable.
- WAP to take a string as input and print it 5 times.
- WAP to take name, age, and city as input and display: "My name is [name], I am [age] years old and I live in [city]."






Python Assignment Solutions1. Calculate area of triangle using Heron’s formulaHeron's formula is $Area = \sqrt{s(s-a)(s-b)(s-c)}$, where $s$ is the semi-perimeter.

import math

a = float(input("Enter side a: "))
b = float(input("Enter side b: "))
c = float(input("Enter side c: "))

# Calculate semi-perimeter
s = (a + b + c) / 2

# Calculate area
area = math.sqrt(s * (s - a) * (s - b) * (s - c))
print(f"The area of the triangle is: {area}")


2. Convert a floating point number into an integer

f_num = 12.85
i_num = int(f_num)
print(f"Integer version: {i_num}") # Output: 12

3. Convert an integer into a floating point number

i_num = 50
f_num = float(i_num)
print(f"Float version: {f_num}") # Output: 50.0

4. Calculate number of seconds in a day

seconds_in_day = 24 * 60 * 60
print(f"Seconds in a day: {seconds_in_day}")

5. Convert Fahrenheit into Celsius
Formula: $C = (F - 32) \times 5/9$

f_temp = float(input("Enter temperature in Fahrenheit: "))
c_temp = (f_temp - 32) * 5/9
print(f"{f_temp}°F is equal to {c_temp}°C")

6. Swap two numbers without using a third variable

x = int(input("Enter x: "))
y = int(input("Enter y: "))

x, y = y, x

print(f"After swapping: x = {x}, y = {y}")

7. Take a string as input and print it 5 times

text = input("Enter a string: ")
print((text + " ") * 5)

8. Take Name, Age, and City as input and display the sentence

name = input("Enter your name: ")
age = input("Enter your age: ")
city = input("Enter your city: ")

print(f"My name is {name}, I am {age} years old and I live in {city}.")



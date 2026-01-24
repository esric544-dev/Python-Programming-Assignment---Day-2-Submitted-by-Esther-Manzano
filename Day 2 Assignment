Python Programming Assignment - Day 2
Submitted by:** Esther Manzano  
Date:December 26, 2025

Assignment
WAP to calculate area of circle
WAP to demonstrate the use of relational operator.
WAP to calculate average of two numbers.
To convert degree Fahrenheit into degree Celsius.
To calculate the total amount of money in piggybank, given the coins of Rs.10, Rs5, Rs2 and Rs1.
To calculate the bill amount for an item given its quality sold, value, discount and tax.
WAP to calculate area of triangle using Heron’s formula.
WAP to convert a floating point number into corresponding integer.
WAP to convert an integer into corresponding floating point number.
WAP to calculate number of seconds in a day.

WAP to calculate area of circle WAP to demonstrate the use of relational operator.

import math
radius = float(input("Enter the radius: "))
area = math.pi * (radius ** 2)
print("Area of the circle is:", area)

<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>AI Chatbot using Amazon Bedrock</title>
  <style>
    body {
      margin: 0;
      font-family: 'Segoe UI', sans-serif;
      background-color: #f5f8fa;
      display: flex;
      flex-direction: column;
      height: 100vh;
    }

    header {
      background-color: #232f3e;
      color: white;
      padding: 1rem;
      text-align: center;
      font-size: 1.5rem;
      font-weight: bold;
    }

    #chatBox {
      flex: 1;
      padding: 1rem;
      overflow-y: auto;
      display: flex;
      flex-direction: column;
      gap: 1rem;
    }

    .message {
      max-width: 80%;
      padding: 0.75rem 1rem;
      border-radius: 12px;
      font-size: 1rem;
      line-height: 1.4;
    }

    .user {
      align-self: flex-end;
      background-color: #0073bb;
      color: white;
    }

    .bot {
      align-self: flex-start;
      background-color: #e1ecf4;
      color: #333;
    }

    footer {
      padding: 1rem;
      display: flex;
      gap: 0.5rem;
      background-color: white;
      border-top: 1px solid #ddd;
    }

    input[type="text"] {
      flex: 1;
      padding: 0.75rem;
      font-size: 1rem;
      border: 1px solid #ccc;
      border-radius: 8px;
      outline: none;
    }

    button {
      padding: 0.75rem 1rem;
      background-color: #ff9900;
      border: none;
      border-radius: 8px;
      color: white;
      font-weight: bold;
      cursor: pointer;
      transition: background-color 0.3s ease;
    }

    button:hover {
      background-color: #e48c00;
    }
  </style>
</head>
<body>

  <header>🤖 AI Chatbot — Powered by Amazon Bedrock</header>

  <div id="chatBox"></div>

  <footer>
    <input type="text" id="userInput" placeholder="Type your message..." />
    <button onclick="sendMessage()">Send</button>
  </footer>

  <script>
    let history = [];

    async function sendMessage() {
      const userInput = document.getElementById('userInput');
      const message = userInput.value.trim();
      if (!message) return;

      // Show user message
      addMessage(message, 'user');

      // Call backend
      const response = await fetch('https://4byaja0ff4.execute-api.us-east-1.amazonaws.com/dev', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message, history })
      });

      const data = await response.json();
      const botReply = data.response;

      // Show bot message
      addMessage(botReply, 'bot');

      // Update history
      history.push({ user: message, assistant: botReply });

      // Reset input
      userInput.value = '';
    }

    function addMessage(text, sender) {
      const msg = document.createElement('div');
      msg.classList.add('message', sender);
      msg.textContent = text;
      document.getElementById('chatBox').appendChild(msg);
      msg.scrollIntoView({ behavior: 'smooth' });
    }
  </script>

</body>
</html>

# New Section

 WAP to calculate average of two numbers.

a = float(input("Enter first number (a): "))
b = float(input("Enter second number (b): "))
print("a == b:", a == b)
print("a != b:", a != b)
print("a > b :", a > b)
print("a < b :", a < b)

To convert degree Fahrenheit into degree Celsius.

f = float(input("Enter temperature in Fahrenheit: "))
c = (f - 32) * 5/9
print("Temperature in Celsius is:", c)

To calculate the total amount of money in piggybank, given the coins of Rs.10, Rs5, Rs2 and Rs1.

r10 = int(input("Enter number of Rs.10 coins: "))
r5 = int(input("Enter number of Rs.5 coins: "))
r2 = int(input("Enter number of Rs.2 coins: "))
r1 = int(input("Enter number of Rs.1 coins: "))
total = (r10 * 10) + (r5 * 5) + (r2 * 2) + (r1 * 1)
print("Total amount in piggybank: Rs.", total)

To calculate the bill amount for an item given its quality sold, value, discount and tax.

qty = int(input("Enter quantity sold: "))
val = float(input("Enter value per item: "))
disc = float(input("Enter discount percentage: "))
tax = float(input("Enter tax percentage: "))

bill = qty * val
bill_after_discount = bill - (bill * disc / 100)
final_bill = bill_after_discount + (bill_after_discount * tax / 100)
print("Final Bill Amount: Rs.", final_bill)

WAP to calculate area of triangle using Heron’s formula.

import math
a = float(input("Enter side A: "))
b = float(input("Enter side B: "))
c = float(input("Enter side C: "))
s = (a + b + c) / 2
area = math.sqrt(s * (s - a) * (s - b) * (s - c))
print("Area of the triangle is:", area)

WAP to convert a floating point number into corresponding integer.

num = float(input("Enter a floating point number: "))
print("Integer version:", int(num))

WAP to convert an integer into corresponding floating point number.

num = int(input("Enter an integer: "))
print("Floating point version:", float(num))

WAP to calculate number of seconds in a day.

hours = 24
minutes = 60
seconds = 60
total_seconds = hours * minutes * seconds
print("Total seconds in a day:", total_seconds)

Python Programming Assignment - Day 2
Submitted by:** Esther Manzano  
Date:December 26, 2025

Assignment
WAP to calculate area of circle
WAP to demonstrate the use of relational operator.
WAP to calculate average of two numbers.
To convert degree Fahrenheit into degree Celsius.
To calculate the total amount of money in piggybank, given the coins of Rs.10, Rs5, Rs2 and Rs1.
To calculate the bill amount for an item given its quality sold, value, discount and tax.
WAP to calculate area of triangle using Heron’s formula.
WAP to convert a floating point number into corresponding integer.
WAP to convert an integer into corresponding floating point number.
WAP to calculate number of seconds in a day.

WAP to calculate area of circle WAP to demonstrate the use of relational operator.

import math
radius = float(input("Enter the radius: "))
area = math.pi * (radius ** 2)
print("Area of the circle is:", area)

<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>AI Chatbot using Amazon Bedrock</title>
  <style>
    body {
      margin: 0;
      font-family: 'Segoe UI', sans-serif;
      background-color: #f5f8fa;
      display: flex;
      flex-direction: column;
      height: 100vh;
    }

    header {
      background-color: #232f3e;
      color: white;
      padding: 1rem;
      text-align: center;
      font-size: 1.5rem;
      font-weight: bold;
    }

    #chatBox {
      flex: 1;
      padding: 1rem;
      overflow-y: auto;
      display: flex;
      flex-direction: column;
      gap: 1rem;
    }

    .message {
      max-width: 80%;
      padding: 0.75rem 1rem;
      border-radius: 12px;
      font-size: 1rem;
      line-height: 1.4;
    }

    .user {
      align-self: flex-end;
      background-color: #0073bb;
      color: white;
    }

    .bot {
      align-self: flex-start;
      background-color: #e1ecf4;
      color: #333;
    }

    footer {
      padding: 1rem;
      display: flex;
      gap: 0.5rem;
      background-color: white;
      border-top: 1px solid #ddd;
    }

    input[type="text"] {
      flex: 1;
      padding: 0.75rem;
      font-size: 1rem;
      border: 1px solid #ccc;
      border-radius: 8px;
      outline: none;
    }

    button {
      padding: 0.75rem 1rem;
      background-color: #ff9900;
      border: none;
      border-radius: 8px;
      color: white;
      font-weight: bold;
      cursor: pointer;
      transition: background-color 0.3s ease;
    }

    button:hover {
      background-color: #e48c00;
    }
  </style>
</head>
<body>

  <header>🤖 AI Chatbot — Powered by Amazon Bedrock</header>

  <div id="chatBox"></div>

  <footer>
    <input type="text" id="userInput" placeholder="Type your message..." />
    <button onclick="sendMessage()">Send</button>
  </footer>

  <script>
    let history = [];

    async function sendMessage() {
      const userInput = document.getElementById('userInput');
      const message = userInput.value.trim();
      if (!message) return;

      // Show user message
      addMessage(message, 'user');

      // Call backend
      const response = await fetch('https://4byaja0ff4.execute-api.us-east-1.amazonaws.com/dev', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message, history })
      });

      const data = await response.json();
      const botReply = data.response;

      // Show bot message
      addMessage(botReply, 'bot');

      // Update history
      history.push({ user: message, assistant: botReply });

      // Reset input
      userInput.value = '';
    }

    function addMessage(text, sender) {
      const msg = document.createElement('div');
      msg.classList.add('message', sender);
      msg.textContent = text;
      document.getElementById('chatBox').appendChild(msg);
      msg.scrollIntoView({ behavior: 'smooth' });
    }
  </script>

</body>
</html>

# New Section

 WAP to calculate average of two numbers.

a = float(input("Enter first number (a): "))
b = float(input("Enter second number (b): "))
print("a == b:", a == b)
print("a != b:", a != b)
print("a > b :", a > b)
print("a < b :", a < b)

To convert degree Fahrenheit into degree Celsius.

f = float(input("Enter temperature in Fahrenheit: "))
c = (f - 32) * 5/9
print("Temperature in Celsius is:", c)

To calculate the total amount of money in piggybank, given the coins of Rs.10, Rs5, Rs2 and Rs1.

r10 = int(input("Enter number of Rs.10 coins: "))
r5 = int(input("Enter number of Rs.5 coins: "))
r2 = int(input("Enter number of Rs.2 coins: "))
r1 = int(input("Enter number of Rs.1 coins: "))
total = (r10 * 10) + (r5 * 5) + (r2 * 2) + (r1 * 1)
print("Total amount in piggybank: Rs.", total)

To calculate the bill amount for an item given its quality sold, value, discount and tax.

qty = int(input("Enter quantity sold: "))
val = float(input("Enter value per item: "))
disc = float(input("Enter discount percentage: "))
tax = float(input("Enter tax percentage: "))

bill = qty * val
bill_after_discount = bill - (bill * disc / 100)
final_bill = bill_after_discount + (bill_after_discount * tax / 100)
print("Final Bill Amount: Rs.", final_bill)

WAP to calculate area of triangle using Heron’s formula.

import math
a = float(input("Enter side A: "))
b = float(input("Enter side B: "))
c = float(input("Enter side C: "))
s = (a + b + c) / 2
area = math.sqrt(s * (s - a) * (s - b) * (s - c))
print("Area of the triangle is:", area)

WAP to convert a floating point number into corresponding integer.

num = float(input("Enter a floating point number: "))
print("Integer version:", int(num))

WAP to convert an integer into corresponding floating point number.

num = int(input("Enter an integer: "))
print("Floating point version:", float(num))

WAP to calculate number of seconds in a day.

hours = 24
minutes = 60
seconds = 60
total_seconds = hours * minutes * seconds
print("Total seconds in a day:", total_seconds)

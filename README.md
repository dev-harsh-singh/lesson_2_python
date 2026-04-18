📌 Python Basics: Input, Type Conversion & Arithmetic Operations

This project demonstrates fundamental concepts of Python programming, including:

Taking user input
Understanding string vs integer input
Type conversion
Performing arithmetic operations
Checking variable data types
🚀 Features

✔️ Accepts user input as strings
✔️ Demonstrates string concatenation
✔️ Converts input into integers using type casting
✔️ Performs addition of numbers
✔️ Calculates remainder using modulus operator
✔️ Displays data types of variables

🧠 Concepts Covered

1. User Input in Python

By default, the input() function takes input as a string.

a = input("Enter the first number: ")
b = input("Enter the second number: ")
2. String Concatenation

When you add two strings, Python joins (concatenates) them instead of performing arithmetic addition.

print(a + b)

Example:

Input: 2 and 3  
Output: 23

3. Type Conversion (Casting)

To perform mathematical operations, inputs must be converted into integers.

c = int(input("Enter the first number: "))
d = int(input("Enter the second number: "))
4. Addition of Numbers
print(c + d)
5. Modulus Operation (Remainder)
print(c % d)
6. Checking Data Types
e = type(a), type(c)
print(e)
🛠️ How to Run
Make sure you have Python installed (Python 3.x recommended)
Clone this repository:
git clone https://github.com/your-username/your-repo-name.git
Navigate to the project folder:
cd your-repo-name
Run the script:
python 2_python.py

📷 Sample Output

Enter the first number: 5
Enter the second number: 3
your first number is  5
your second number is  3
join first and second number is  53

Enter the first number: 5
Enter the second number: 3
your first number is  5
your second number is  3
sum of first and second number is  8
Remender is  2
type of variable a and c is  (<class 'str'>, <class 'int'>)

📚 Learning Outcome

After running this program, you will understand:
Difference between string and integer input
Importance of type casting
Basic arithmetic operations in Python
How Python handles user input internally

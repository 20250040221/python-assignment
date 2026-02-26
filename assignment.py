# 1) Positive, Negative or Zero
num = float(input("Enter a number: "))

if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")


# 2) Average of 3 Values
v1 = float(input("Enter value 1: "))
v2 = float(input("Enter value 2: "))
v3 = float(input("Enter value 3: "))

average = (v1 + v2 + v3) / 3
print("Average =", average)


# 3) Adult or Minor
age = int(input("Enter age: "))

if age >= 17:
    print("Adult")
else:
    print("Minor")


# 4) Simple Discount
price = float(input("Enter item price: "))

if price >= 100000:
    discount = price * 0.10
else:
    discount = 0

total_payment = price - discount
print("Total payment =", total_payment)


# 5) Largest of 2 Numbers
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

if num1 > num2:
    print("Largest number =", num1)
else:
    print("Largest number =", num2)
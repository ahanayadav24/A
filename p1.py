# p1 Python Basics: Variables, Data Types and Operators

# 1. Hello World
print("hello world")

# 2. Variables
name = "Akash"
age = 21
print("Name:", name)
print("Age:", age)

# 3. Data Types
a = 10
b = 5.7
c = "Akash"
d = True
print(a, type(a))
print(b, type(b))
print(c, type(c))
print(d, type(d))

#list
val = [1, 2, True, "Akash"]
print(val, type(val))

#indexing
print(val[2])

#arr
num = [1, 2, 3, 4, 5]
print(num, type(num))

# 4. Binary & Ternary
a = 5
b = 10
#binary Operator
print(a+b)
#ternary Operator
print(a, "is Small" if (a<b) else "is greater")

# 5. Arithmetic Operators
#Arithmetic Operator(+ - * / ** //)
a = 5
b = 10
print("Addition is:", a+b)
print("Subtraction is:", a-b)
print("Multiplication is:", a*b)
print("Division is:", a/b)
print("Exponent{Power} is:", a**b)
print("Floor division is:", a//b)

# 6. Assignment Operators
c = 3
print(c)
c += 4
print(c)
c -= 4
print(c)
c *= 4
print(c)
c /= 4
print(c)

# 7. Comparison Operators
a = 5
b = 10
print(a == b)
print(a != b)
print(a < b)
print(a > b)
print(a <= b)
print(a >= b)

# 8. Logical Operators
x = 5
y = 10
print(x > 0 and y < 10)
print(x > 0 or y < 10)
print(not (x > 0))

# 9. Identity & Membership
i = [1, 2, 3]
j = [1, 2, 3]
k = i

# identity operators
print(i is k)
print(i is j)
print(i is not j)

# membership operators
print(2 in i)
print("A" not in j)

# 10. Input and Output
name = input("Enter your name: ")
age = input("Enter your age: ")
print("Hello", name)
print("Your age is", age)

# 11. Addition
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
sum = a + b
print("Sum =", sum)

# p2 Conditional Statements and Loops

# 1. If-Else
cart_value = int(input("Enter the Cart Value - "))
isPrime = False

if cart_value >= 500:
    print("Delivery is Free")
    if isPrime:
        print("20% off on your cart value:", cart_value * 20 / 100)
        print("Total Bill is:", cart_value - cart_value * 20 / 100)
    else:
        print("10% off on your cart value:", cart_value * 10 / 100)
        print("Total Price to Pay:", cart_value - cart_value * 10 / 100)
else:
    print("Delivery Fees payable:", cart_value * 10 / 100)
    if isPrime:
        print("You Get 20% off on your cart value:", cart_value * 20 / 100)
        print("Total Bill is:", cart_value + cart_value * 10 / 100 - cart_value * 20 / 100)
    else:
        print("You Get 10% off on your cart value:", cart_value * 10 / 100)
        print("Total Price to Pay:", cart_value + cart_value * 10 / 100 - cart_value * 10 / 100)

# 2. For Loop over a List
lst = ["APPLE", "MANGO", "BANANA"]
for i in lst:
    print(i)

# 3. Print Even Numbers
for num in range(2, 101, 2):
    print(num, end=" ")

# 4. Print Table
NUM = int(input("Enter A Number:\n"))
for N in range(1, 11):
    print(NUM, "*", N, "=", NUM * N)

# 5. Reverse Numbers
for num in range(100, 0, -1):
    print(num, end=" ")

# 6. Calculator
def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    return a / b

def calculator():
    print("Addition:", add(20, 10))
    print("Subtraction:", sub(20, 10))
    print("Multiplication:", mul(20, 10))
    print("Division:", div(20, 10))

calculator()

# 7. Temperature
c = float(input("Enter the temp in celsius: "))

def temp(c):
    f = (c * 1.8) + 32
    return f

val = temp(c)
print(val, "in Fahrenheit")

# 8. Even or Odd
num = int(input("Enter the number: "))

def eoro(num):
    if num % 2 == 0:
        return "even"
    else:
        return "odd"

value = eoro(num)
print(value)

# 9. E-Commerce Orders
products = {
    "P101": {"name": "Laptop", "price": 45000, "stock": 5},
    "P102": {"name": "Headphones", "price": 1500, "stock": 10},
    "P103": {"name": "Keyboard", "price": 800, "stock": 15},
    "P104": {"name": "Mouse", "price": 500, "stock": 20}
}

orders = []

# 1. Display Products
def display_products():
    print("\n--- PRODUCT LIST ---")
    for pid, p in products.items():
        print(pid, p["name"], "Price:", p["price"], "Stock:", p["stock"])

# 2. Place Order
def place_order():
    pid = input("Enter Product ID: ")
    if pid not in products:
        print("Product not found!")
        return
    qty = int(input("Enter Quantity: "))
    if qty <= 0 or qty > products[pid]["stock"]:
        print("Invalid quantity or not enough stock!")
        return
    products[pid]["stock"] -= qty
    total = products[pid]["price"] * qty
    orders.append([products[pid]["name"], qty, total])
    print("Order placed successfully!")
    print("Total Amount:", total)

# 3. Display Orders
def display_orders():
    print("\n--- ORDER HISTORY ---")
    if len(orders) == 0:
        print("No orders found.")
    for name, qty, total in orders:
        print(name, "x", qty, "=", total)

# Main Menu
while True:
    print("\n1. Display Products")
    print("2. Place Order")
    print("3. Display Orders")
    print("0. Exit")
    choice = input("Enter Your Choice: ")

    if choice == "1":
        display_products()
    elif choice == "2":
        place_order()
    elif choice == "3":
        display_orders()
    elif choice == "0":
        print("Thank You! Program Closed.")
        break
    else:
        print("Invalid Choice!")

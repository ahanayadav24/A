# p4 Exception Handling

# 1. Division by Zero
try:
    a = int(input("Enter a first number: "))
    b = int(input("Enter a second number: "))
    print("Division:", a / b)
except ZeroDivisionError:
    print("Entered number is zero, which is not divisible...")

# 2. raise/else/finally
x = 4
y = 2
try:
    if x == 0 or y == 0:
        raise ValueError
except ValueError:
    print("Number is Zero")
else:
    print(x * y)
finally:
    print("Done")

# 3. Custom Exceptions
class InsufficientStockError(Exception):
    pass

class InvalidPriceError(Exception):
    pass

# User Defined Function
def place_order(name, price, stock, quantity):
    try:
        if price <= 0:
            raise InvalidPriceError("Price must be greater than zero!")
        if quantity <= 0:
            raise ValueError("Quantity must be positive!")
        if quantity > stock:
            raise InsufficientStockError("Not enough stock available!")

        total = price * quantity
        stock = stock - quantity
        print("\nOrder placed successfully!")
        print("Product:", name)
        print("Total Amount:", total)
        print("Remaining Stock:", stock)

    except InvalidPriceError as e:
        print("Price Error:", e)
    except ValueError as e:
        print("Input Error:", e)
    except InsufficientStockError as e:
        print("Stock Error:", e)
    except Exception as e:
        print("Unexpected Error:", e)
    finally:
        print("Order processing completed.")

# Main Program
try:
    name = input("Enter Product Name: ")
    price = float(input("Enter Product Price: "))
    stock = int(input("Enter Available Stock: "))
    quantity = int(input("Enter Order Quantity: "))
    place_order(name, price, stock, quantity)
except ValueError:
    print("Invalid Input! Please enter correct numbers.")

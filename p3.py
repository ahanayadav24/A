# p3 Object-Oriented Programming

# 1. Class and Object
class pqr:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        return self.name, self.age

obj = pqr("Akash", 21)
print(obj.display())

# 2. Inheritance
# 1. Parent Class
class Product:
    def __init__(self, name, price):
        self.name = name
        self.__price = price  # Encapsulation

    # Getter method
    def get_price(self):
        return self.__price

    def display(self):
        print("Product:", self.name)
        print("Price:", self.__price)

# 2. Child Class
class Electronic(Product):
    def __init__(self, name, price, warranty):
        super().__init__(name, price)
        self.warranty = warranty

    # Polymorphism
    def display(self):
        print("\nElectronic Product:", self.name)
        print("Price:", self.get_price())
        print("Warranty:", self.warranty, "years")

# 3. Another Child Class
class Clothing(Product):
    def __init__(self, name, price, size):
        super().__init__(name, price)
        self.size = size

    # Polymorphism
    def display(self):
        print("\nClothing Product:", self.name)
        print("Price:", self.get_price())
        print("Size:", self.size)

# 4. Creating Objects
p1 = Electronic("Laptop", 45000, 2)
p2 = Clothing("Shirt", 800, "Large")

# 5. Display Information
p1.display()
p2.display()

# 6. Encapsulation
print("\nPrice using getter:", p1.get_price())

# p6 Iterators and Generators

# 1. Iterator & Generator
# Iterator
a = [1, 2, 3, 4, 5]
my_iterator = iter(a)
print("Iterator Elements:")
for i in my_iterator:
    print(i)

# Generator Function
def num():
    for i in range(10):
        yield i * 10

print("\nGenerator Elements:")
for n in num():
    print(n)

# 2. Custom Iterator
class Countdown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value

print("Countdown:")
for n in Countdown(5):
    print(n, end=" ")

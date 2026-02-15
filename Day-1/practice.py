# 1. A Simple Dog Class
class Dog:
    def __init__(self, name, breed):
        self.name = name        # Attribute
        self.breed = breed      # Attribute

    def bark(self):             # Method
        return f"{self.name} says Woof!"

# 2. A Video Game Character
class Hero:
    def __init__(self, alias, power_level):
        self.alias = alias
        self.power_level = power_level

    def train(self):
        self.power_level += 10
        print(f"{self.alias} trained! Power is now {self.power_level}.")

# 3. A Digital Book
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_read = False

    def mark_as_read(self):
        self.is_read = True

# Let's see them in action!
my_dog = Dog("Buddy", "Golden Retriever")
print(my_dog.bark())
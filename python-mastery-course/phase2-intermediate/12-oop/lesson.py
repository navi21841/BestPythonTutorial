# ============================================================
# TOPIC 12: OBJECT-ORIENTED PROGRAMMING (OOP)
# ============================================================
# OOP is a way of organizing code around "objects" — bundles
# of data (attributes) and behavior (methods).
#
# WHY OOP?
# - Models real-world things naturally
# - Encapsulates data and logic together
# - Enables code reuse through inheritance
# - Makes complex systems manageable
# - Used in all major frameworks (Django, FastAPI, etc.)
# ============================================================

# ------------------------------------------------------------
# 12.1 CLASSES AND OBJECTS
# ------------------------------------------------------------
# A class is a blueprint. An object is an instance of that class.
# Think: class = cookie cutter, object = cookie

class Dog:
    # Class attribute (shared by all instances)
    species = "Canis familiaris"

    # Constructor — called when creating a new object
    def __init__(self, name, age, breed):
        # Instance attributes (unique to each object)
        self.name = name
        self.age = age
        self.breed = breed

    # Method — a function that belongs to the class
    def bark(self):
        return f"{self.name} says Woof!"

    def description(self):
        return f"{self.name} is a {self.age}-year-old {self.breed}"

# Creating objects (instances):
dog1 = Dog("Buddy", 3, "Golden Retriever")
dog2 = Dog("Max", 5, "German Shepherd")

print(dog1.name)           # Buddy
print(dog1.bark())         # Buddy says Woof!
print(dog2.description())  # Max is a 5-year-old German Shepherd
print(Dog.species)         # Canis familiaris
print(dog1.species)        # Canis familiaris

# ------------------------------------------------------------
# 12.2 THE __init__ METHOD (Constructor)
# ------------------------------------------------------------
# __init__ is called automatically when you create an object.
# self refers to the current instance.

class Person:
    def __init__(self, name, age):
        self.name = name    # Assign parameter to instance attribute
        self.age = age
        print(f"Created Person: {name}")

    def greet(self):
        return f"Hi, I'm {self.name}"

p = Person("Alice", 25)   # Output: Created Person: Alice
print(p.greet())           # Hi, I'm Alice

# ------------------------------------------------------------
# 12.3 INSTANCE vs CLASS ATTRIBUTES
# ------------------------------------------------------------
class Student:
    # Class attribute — shared by ALL instances
    school = "Python Academy"
    student_count = 0

    def __init__(self, name):
        self.name = name    # Instance attribute — unique per object
        Student.student_count += 1

s1 = Student("Alice")
s2 = Student("Bob")

print(s1.school)           # Python Academy (from class)
print(s2.school)           # Python Academy (from class)
print(Student.student_count) # 2

# Changing class attribute affects all instances:
Student.school = "Code Academy"
print(s1.school)           # Code Academy
print(s2.school)           # Code Academy

# Changing instance attribute only affects that instance:
s1.school = "Alice's School"
print(s1.school)           # Alice's School (instance override)
print(s2.school)           # Code Academy (still class value)

# ------------------------------------------------------------
# 12.4 METHODS — Functions Inside Classes
# ------------------------------------------------------------
class Calculator:
    def __init__(self):
        self.history = []

    # Regular method — takes self as first parameter
    def add(self, a, b):
        result = a + b
        self.history.append(f"{a} + {b} = {result}")
        return result

    def subtract(self, a, b):
        result = a - b
        self.history.append(f"{a} - {b} = {result}")
        return result

    def show_history(self):
        for entry in self.history:
            print(entry)

calc = Calculator()
calc.add(5, 3)
calc.subtract(10, 4)
calc.add(1, 1)
calc.show_history()

# ------------------------------------------------------------
# 12.5 INHERITANCE — Reusing Code from Parent Classes
# ------------------------------------------------------------
# Child class inherits from Parent class.
# Child gets all parent's attributes and methods.

class Animal:
    def __init__(self, name, sound):
        self.name = name
        self.sound = sound

    def speak(self):
        return f"{self.name} says {self.sound}!"

    def __str__(self):
        return f"{self.name} the Animal"

# Child class inherits from Animal:
class Cat(Animal):
    def __init__(self, name, indoor=True):
        super().__init__(name, "Meow")  # Call parent's __init__
        self.indoor = indoor

    # Override parent method:
    def speak(self):
        return f"{self.name} purrs and says {self.sound}!"

    # Add new method:
    def scratch(self):
        return f"{self.name} scratches the furniture!"

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name, "Woof")
        self.breed = breed

    def fetch(self, item):
        return f"{self.name} fetches the {item}!"

cat = Cat("Whiskers")
dog = Dog("Buddy", "Labrador")

print(cat.speak())       # Whiskers purrs and says Meow!
print(cat.scratch())     # Whiskers scratches the furniture!
print(dog.speak())       # Buddy says Woof!
print(dog.fetch("ball")) # Buddy fetches the ball!

# isinstance checks:
print(isinstance(cat, Cat))     # True
print(isinstance(cat, Animal))  # True (Cat inherits from Animal)
print(isinstance(dog, Cat))     # False

# ------------------------------------------------------------
# 12.6 ENCAPSULATION — Hiding Internal Details
# ------------------------------------------------------------
# Convention: _ prefix = "protected", __ prefix = "private"

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner          # Public
        self._account_type = "checking"  # Protected (convention)
        self.__balance = balance    # Private (name mangling)

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return True
        return False

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            return True
        return False

    def get_balance(self):
        return self.__balance

    # Property — controlled access to private attribute
    @property
    def balance(self):
        return self.__balance

account = BankAccount("Alice", 1000)
account.deposit(500)
account.withdraw(200)
print(account.get_balance())  # 1300
print(account.balance)        # 1300 (using property)
# print(account.__balance)    # AttributeError! Private.

# ------------------------------------------------------------
# 12.7 POLYMORPHISM — Same Interface, Different Behavior
# ------------------------------------------------------------
# Different classes can implement the same method name
# with different behavior.

class Shape:
    def area(self):
        raise NotImplementedError("Subclass must implement area()")

    def __str__(self):
        return f"{self.__class__.__name__} (area: {self.area():.2f})"

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14159 * self.radius ** 2

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height

# All shapes work the same way:
shapes = [Circle(5), Rectangle(4, 6), Triangle(3, 8)]
for shape in shapes:
    print(shape)

# ------------------------------------------------------------
# 12.8 MAGIC METHODS (Dunder Methods)
# ------------------------------------------------------------
# Special methods that Python calls automatically.
# They start and end with __ (double underscore).

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    # String representation for developers
    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

    # String representation for users
    def __str__(self):
        return f"({self.x}, {self.y})"

    # Addition: v1 + v2
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    # Subtraction: v1 - v2
    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)

    # Multiplication: v * scalar
    def __mul__(self, scalar):
        return Vector(self.x * scalar, self.y * scalar)

    # Equality: v1 == v2
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    # Length: len(v) — returns magnitude as int
    def __abs__(self):
        return (self.x ** 2 + self.y ** 2) ** 0.5

    # Boolean: bool(v)
    def __bool__(self):
        return self.x != 0 or self.y != 0

    # Indexing: v[0], v[1]
    def __getitem__(self, index):
        if index == 0:
            return self.x
        elif index == 1:
            return self.y
        raise IndexError("Vector index out of range")

    # Iteration: for x in v
    def __iter__(self):
        yield self.x
        yield self.y

v1 = Vector(3, 4)
v2 = Vector(1, 2)

print(v1)           # (3, 4)
print(repr(v1))     # Vector(3, 4)
print(v1 + v2)      # (4, 6)
print(v1 - v2)      # (2, 2)
print(v1 * 3)       # (9, 12)
print(v1 == v2)     # False
print(abs(v1))      # 5.0
print(v1[0])        # 3
print(list(v1))     # [3, 4]

# ------------------------------------------------------------
# 12.9 DATA CLASSES (Python 3.7+)
# ------------------------------------------------------------
# A shortcut for classes that mainly store data.

from dataclasses import dataclass, field

@dataclass
class Product:
    name: str
    price: float
    quantity: int = 0
    tags: list = field(default_factory=list)

    # Computed property
    @property
    def total(self):
        return self.price * self.quantity

    def add_tag(self, tag):
        if tag not in self.tags:
            self.tags.append(tag)

p = Product("Laptop", 999.99, 5)
print(p)           # Product(name='Laptop', price=999.99, quantity=5, tags=[])
print(p.total)     # 4999.95
p.add_tag("electronics")
print(p)

# ------------------------------------------------------------
# 12.10 ABSTRACT BASE CLASSES
# ------------------------------------------------------------
# Force subclasses to implement certain methods.

from abc import ABC, abstractmethod

class Database(ABC):
    @abstractmethod
    def connect(self):
        pass

    @abstractmethod
    def query(self, sql):
        pass

    @abstractmethod
    def close(self):
        pass

# This will fail — can't instantiate abstract class:
# db = Database()  # TypeError!

class SQLiteDatabase(Database):
    def connect(self):
        print("Connecting to SQLite...")

    def query(self, sql):
        print(f"Executing: {sql}")
        return []

    def close(self):
        print("Closing SQLite connection")

db = SQLiteDatabase()
db.connect()
db.query("SELECT * FROM users")
db.close()

# ============================================================
# COMMON MISTAKES
# ============================================================

# MISTAKE 1: Forgetting self
# class MyClass:
#     def method():        # Missing self!
#         pass
# Fix: def method(self):

# MISTAKE 2: Not calling super().__init__()
# class Child(Parent):
#     def __init__(self):
#         # Forgot to call Parent.__init__()!
# Fix: super().__init__()

# MISTAKE 3: Mutable class attributes
# class Bad:
#     items = []         # Shared between ALL instances!
# Fix: Initialize in __init__: self.items = []

# ============================================================
# EXERCISES
# ============================================================

# EXERCISE 1: Library system
# Create classes: Book, Author, Library
# - Book has title, author, isbn, available (bool)
# - Author has name, books (list)
# - Library has name, books (list), methods to add/remove/checkout/return

# YOUR CODE HERE:


# EXERCISE 2: Card game
# Create classes: Card, Deck, Hand
# - Card has suit and rank
# - Deck has 52 cards, shuffle and deal methods
# - Hand holds cards, can add/remove

# YOUR CODE HERE:


# EXERCISE 3: Shape hierarchy
# Create: Shape (abstract) → Circle, Rectangle, Triangle
# Each has area() and perimeter() methods.
# Add a total_area() function that works on a list of shapes.

# YOUR CODE HERE:


# ============================================================
# MINI PROJECT: Employee Management System
# ============================================================
# Build with OOP:
# 1. Employee base class with name, id, salary
# 2. Manager subclass (has department, bonus)
# 3. Developer subclass (has programming languages)
# 4. Company class that manages employees
# 5. Methods: hire, fire, give_raise, department_report

# YOUR CODE HERE:


# SOLUTION:
from datetime import datetime

class Employee:
    _id_counter = 1000

    def __init__(self, name, salary):
        Employee._id_counter += 1
        self.id = Employee._id_counter
        self.name = name
        self.salary = salary
        self.hire_date = datetime.now()

    def give_raise(self, amount):
        self.salary += amount
        print(f"{self.name} received a ${amount} raise. New salary: ${self.salary:,.2f}")

    def __str__(self):
        return f"{self.__class__.__name__}: {self.name} (ID: {self.id}, Salary: ${self.salary:,.2f})"

class Manager(Employee):
    def __init__(self, name, salary, department):
        super().__init__(name, salary)
        self.department = department
        self.bonus = 0

    def set_bonus(self, amount):
        self.bonus = amount

    @property
    def total_compensation(self):
        return self.salary + self.bonus

class Developer(Employee):
    def __init__(self, name, salary, languages=None):
        super().__init__(name, salary)
        self.languages = languages or []

    def add_language(self, language):
        if language not in self.languages:
            self.languages.append(language)

class Company:
    def __init__(self, name):
        self.name = name
        self.employees = []

    def hire(self, employee):
        self.employees.append(employee)
        print(f"Hired {employee.name} as {employee.__class__.__name__}")

    def fire(self, emp_id):
        for emp in self.employees:
            if emp.id == emp_id:
                self.employees.remove(emp)
                print(f"Fired {emp.name}")
                return True
        print(f"Employee {emp_id} not found")
        return False

    def department_report(self):
        departments = {}
        for emp in self.employees:
            if isinstance(emp, Manager):
                dept = emp.department
            else:
                dept = "General"
            departments.setdefault(dept, []).append(emp)

        print(f"\n{'=' * 50}")
        print(f"{self.name} — Department Report")
        print(f"{'=' * 50}")
        for dept, emps in departments.items():
            print(f"\n{dept}:")
            for emp in emps:
                print(f"  {emp}")

# Usage:
company = Company("TechCorp")

mgr = Manager("Alice", 120000, "Engineering")
dev1 = Developer("Bob", 100000, ["Python", "JavaScript"])
dev2 = Developer("Charlie", 95000, ["Go", "Rust"])

company.hire(mgr)
company.hire(dev1)
company.hire(dev2)

mgr.set_bonus(20000)
dev1.add_language("TypeScript")

company.department_report()

# Bank Account

class BankAccount:
    bank_name = "Python National Bank"
    interest_rate = 0.04

    def __init__(self, holders_name, balance):
        self.holders_name = holders_name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"Current balance is {self.balance}")

    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance -= amount
            print(f"deducted ${amount} from your account. remaining balance is ${self.balance}")
        elif self.balance <= amount:
            print("Insufficient balance")
       

    def apply_interest(self):
        self.balance += self.interest_rate * self.balance
        print(self.balance)

BankAccount.interest_rate = 0.06

A1 = BankAccount("Bhaskar", 100000)
A2 = BankAccount("john", 99999)

# A1.deposit(100)
# A1.withdraw(9)
# A1.apply_interest()
# A2.deposit(100)
# A2.withdraw(9)
# A2.apply_interest()



# ShoppingCart

class Product:
    def __init__(self,name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} - ${self.price}"

class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self,product):
        self.items.append(product)

    def total_bill(self):
        return sum(item.price for item in self.items)


p1 = Product("Laptop", 65000)
p2 = Product("Phone", 35000)
p3 = Product("bike", 235000)

cart = ShoppingCart()

cart.add_item(p1)
cart.add_item(p2)
cart.add_item(p3)

print(cart.total_bill())

for item in cart.items:
    print(item)



# Mini Project — Library Management System

class Book:
    librabry_name = "City Central Library"

    def __init__(self, title, author, is_available):
        self.title = title
        self.author = author
        self.is_available = True

    def __str__(self):
        status = "[Available]" if self.is_available else "[Borrowed]"
        return f"{self.title} by {self.author} {status}"

class Member:
    def __init__(self,name,member_id):
        self.name = name
        self.member_id = member_id

    def introduce(self):
        print(f"Member {self.name} (ID: <{self.member_id}>)")

class PremiumMember(Member):
    def __init__(self, name, member_id, max_books = 5):
        super().__init__(name, member_id)
        self.max_books = 5

    def introduce(self):
        print(f"Premium Member {self.name} (ID: <{self.member_id}>) and has max {self.max_books} borrow limit")

    def borrow_book(self, book):
        if book.is_available:
            book.is_available = False
            print(f"{self.name} successfully borrowed '{book.title}")
        else:
            print(f"Already borrowed")

b1 = Book("Python Basics", "John", True)
m1 = PremiumMember("Ravi", "PM001")

print(b1)
m1.borrow_book(b1)
print(b1)

m1.borrow_book(b1)
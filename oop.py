# class Students:
#     def __init__(self,name,age,marks):
#         self.name = name
#         self.age = age
#         self.marks = marks


#     def display(self) :
#         print(f"My name is {self.name}, I am {self.age} and I scored {self.marks} in CS");



# s1 = Students("Atomic", 22,69)
# s2 = Students("lalitha", 26,96)
# s3 = Students("Bhaskar", 20,79)

# s1.display()
# s2.display()
# s3.display()



class Students :
    college = "GCC"
    def __init__(self, name, course):
        self.name = name
        self.course = course

    def __str__(self):
        return f"I am {self.name} and am enrolled in {self.course}. I am from {self.college}"


s1 = Students("Atomic", "AI")
s2 = Students("lalitha", "CS")
s3 = Students("Bhaskar", "WEB")

Students.college = "ABC"

print(s1)
print(s2)
print(s3)



class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print(f"Myself {self.name} and my salary is {self.salary}")

    def check_bonus(self):
        if self.salary >= 50000:
            print("Eligible for bonus")
        else:
            print("Not eligible for bonus")

E1 = Employee("Prasad", 56000)
E2 = Employee("Sai", 36000)
E3 = Employee("John", 96000)

E1.display()
E2.display()
E3.display()

E1.check_bonus()
E2.check_bonus()
E3.check_bonus()


class Book:
    def __init__(self,title,author):
        self.title = title
        self.author = author

    def __str__(self):
        return f"I like this book {self.title} written by {self.author}"

B1 = Book("python","john")
B2 = Book("wings of fire","Me")
B3 = Book("CS","brad")

print(B1)
print(B2)
print(B3)





class Person:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        print(f"My name is {self.name}")

class Student(Person):
    def __init__(self,name, course):
         super().__init__(name)
         self.course = course

    def study(self):
        print(f"{self.name} is studying Python")


st1 = Student("Ravi", "Python")
st2 = Student("tom", "AI")

st1.introduce()
st1.study()







class Vehicle:
    def __init__(self, brand):
        self.brand = brand

    def start(self):
        print("Vehicle started")

class Car(Vehicle):
    def __init__(self, brand):
        super().__init__(brand)

    def start(self):
        print("Car started!")

C1 = Car("BMW")
C2 = Car("Porsche")
print(C1.brand)
print(C2.brand)
C1.start()
C2.start()
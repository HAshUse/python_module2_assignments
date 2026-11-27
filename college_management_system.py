class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"{self.name} and i am {self.age} years old")


class student(Person):
    def __init__(self, name, age, course, marks):
        super().__init__(name, age)
        self.course = course
        self.marks = marks

    def introduce(self):
        print(f"My self {self.name} and am {self.age} years old. Currently pursuing {self.course} and scored {self.marks} in it.")

    def __str__(self):
        return f'{self.name}, {self.age}, {self.course}, {self.marks}'

s1 = student("lalitha",20,"BCOM",89)
s2 = student("Ujwala",22,"WEB DEV",79)
s3 = student("Rohit",24,"AI",69)

print(s1)
print(s2)
print(s3)

s1.introduce()
s2.introduce()
s3.introduce()
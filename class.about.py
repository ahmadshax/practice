'''
CLASS
(1) What is class
(2) ordinary vs static properties
(3) special methods

'''


print("==== What is class =====")
# class - blueprint for object creation
# structure - state construction method


class Person():
    # state
    messege = "class state property"

# construction

    def __init__(self, name, age):
        self.name = name
        self.age = age

# method

    def introduce(self):
        print(f"{self.name} says how do u do")

    def say_age(self):
        print(f"{self.name} says i am {self.age}")

    @classmethod
    def explanation(cls):
        print("static method")


person1 = Person("ANDREW", 25)
person2 = Person("MARTIN", 45)
person3 = Person("JUSTIN", 35)


# CALL

# ordinary state
print("person1.name:", person1.name)

# ordinary method
person1.introduce()
person2.say_age()

print("==== ordinary vs static properties =====")

# static state
new_messege = Person.messege
print("new_messege:", new_messege)

# Static method
Person.explanation()

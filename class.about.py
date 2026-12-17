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

print("==== Special/ magic methods =====")
# Python megic methods
# __init__, __new__,__srt__, __call__, __getitem__, __eq__, __len__


class Car ():
    # State
    description = "this class makes cars"

    # Consrtuction

    def __new__(cls, *args):
        print("*__new__*")
        return super(). __new__(cls)

    def __init__(self, name, year):
        self.name = name
        self.year = year

    # method

    def start_engine(self):
        print(f"the {self.name} started engine")

    def stop_engine(self):
        print(f"the {self.name} stoped engine")

    def __str__(self):
        return f"the car.name: {self.name} was produced in {self.year} year"

    def __call__(self):
        print("object called as a function")
        return True


my_car = Car("FERARRI", 2026)
my_car.start_engine()
my_car.stop_engine()

print("--------")

your_car = Car("TOYOTA", 2027)
print(your_car)
response = your_car()
print("response", response)

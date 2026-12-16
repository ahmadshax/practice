'''
FUNCTIONS
(1) Define and Call
(2) Parametr and Argument
(3) Keybord and default arguments
(4) Scope
'''

print("====== Define (Parametr) and Call(Argument) ======")
# build in function > print(), type()
# Function - reusable block of code!
# Instead of block {} in JAVA , PYTHON uses indentation!


# Define - built
def greet(a):
    print(f"How do u do {a}")


def greeting(b):
    print("Greeting is executed")
    return f"hi {b}"


# Call - execute
result1 = greet("Martin")
print("result1:", result1)

result2 = greeting("Justin")
print("result2:", result2)


print("====== Keybord and default arguments ======")

# Define


def give_greet(name, age=22):

    print("give_greet is executed")
    return f"Hi {name}, you are {age} years old!"


# Call
result3 = give_greet(name="Justin", age=29)
print("result3", result3)

result4 = give_greet(name="John")
print("result3", result4)


print("====== Scope ======")

b = 100  # 3

# Define


def caculate(a, b):  # 2
    c = a*b  # 1
    print(f"the c value {c}")


# Call
caculate(5, 50)

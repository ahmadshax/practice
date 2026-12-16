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

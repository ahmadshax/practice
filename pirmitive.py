print("====== NUMBERS ======")


# In Java veriable is name of storage location
# In Python veriable is named referance

count = 100
count_type = type(count)
print(f"the count:{count} and types:{count_type} ")
result1 = count.bit_count()  # Method
result2 = count.numerator  # State

print(result1, result2)


print("==== string ====")


# METHODS: upper() lower() title() find() replace()

course = "AI Python FullStack"
result = type(course)

print(f"the result (1): {result}")
result = course.title()

print(f"the result (2): {result}")
result = course.upper()

print(f"the result (3): {result}")
result = course. replace("FullStack", "MasterClass")

print(f"the result (4): {result}")


print("===== boolean =====")


# functions > type() input() bool() int() str()"

y = input("Give your value for y: ")
print("y:", y)

result = y.isnumeric()
print(f"the input value is numeric: {result}")

# TRUTHY vs FALSY value

# TRUTHY: True 100 -100 "MIT"

# FALSY: False 0 "" None
test_falsy = "" or False or None or 0

print("test_falsy:", bool(test_falsy))

test_truthy = "MIT"
print("test_truthly:", bool(test_truthy))

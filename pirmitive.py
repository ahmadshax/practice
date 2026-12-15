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

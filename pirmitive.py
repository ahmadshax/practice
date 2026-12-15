print("====== NUMBERS ======")

# In Java veriable is name of storage location
# In Python veriable is named referance

count = 100
count_type = type(count)
print(f"the count:{count} and types:{count_type} ")
result1 = count.bit_count()  # Method
result2 = count.numerator  # State

print(result1, result2)

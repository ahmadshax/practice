'''
OBJECTS 
(1) What is object
(2) Iterable objects and Range
(3) Dictionry
(4) Error and handling

'''


import array  # Packege
import math   # Packege
from math import ceil


print("====== What is object =======")

# An object has state and method properties
# Everything is object


# DEFINE
print(type("Hello"))
print(type(100))
print(type(True))
print(type(array))
print(type(math))


# Paradigm > Functional poradigma and OOP
# OOP 4 Consepts > Abstraction | Encapsulation | Inheritance | Polomorphism


# CALL
result1 = math.ceil(97.8)
print("result1:", result1)

result1 = math.floor(97.8)
print("result1:", result1)


print("==== Error handling system =====")
car_dict = dict(
    name="Tayota",
    year=2026,
    electric=True
)

try:
    print("passed here")
    a = car_dict.speed
    result = car_dict["origin"]
    print(" result:", result)
except KeyError as err:    # qanday turdagi xatoni ushlash uchun. #only keys
    print("No origin state property found:", err)
except AttributeError as err:   # qanday turdagi xatoni ushlash uchun # method or attrabute
    print("No speed found:", err)

except Exception as err:    # har qanday hato
    print("ERROR", err)
else:                                    # xatolik bolmasa ishlaydi
    print("Executed successfully without errors")
finally:  # xar qanday holatda ishlaydi
    print("Final closing logic")

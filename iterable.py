print("====== Iterable objects and range =======")
# iterable objects > string , dict, tuple, list, range, map, filter

range_ob = range(7)
print("range_ob:", range_ob)


for letter in "ANDREW":
    print(f"the letter:", {letter})

for ele in range_ob:
    print(f"The element :", {ele})

print("====== Dictionary =======")
# dictionry is JSON object
person = {"name": "ANDREW", "age": 25, "single": True}
person_ob = dict(name="ANDREW", age=25, single=True)

print(f"person, {person}")
print(f"person_ob, {person_ob}")


# method : get()
# name= person_ob [name]

name = person_ob.get("name")
hobby = person_ob.get("hobby", "football")
balance = person_ob.get("balance", 900)
print(f"the name {name}, hobby: {hobby} and balance:{balance}")

del person_ob["single"]
for key in person_ob:
    print(f"the key : {key} > value {person_ob.get(key)}")
    print(person_ob.get("name"))

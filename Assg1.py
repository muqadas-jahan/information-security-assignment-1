#TASK#01
list1 = [int(x) for x in input("Enter numbers for first list (space separated): ").split()]
list2 = [int(x) for x in input("Enter numbers for second list (space separated): ").split()]

merged = list1 + list2
merged.sort()

print("Merged and sorted list:", merged)
# TASK#02
smallest=min(merged)
largest=max(merged)
print(smallest)
print(largest)
#TASK#03
birthdays = {
    "Albert Einstein": "03/14/1879",
    "Benjamin Franklin": "01/17/1706",
    "Ada Lovelace": "12/10/1815"
}

print("Welcome to the birthday dictionary. We know the birthdays of:")
for name in birthdays:
    print(name)

name = input("Who's birthday do you want to look up? ")
if name in birthdays:
    print(f"{name}'s birthday is {birthdays[name]}")
else:
    print("Sorry, I don't know that person.")
    #TASK#04
sample_dict = {
    "name": "Kelly",
    "age": 25,
    "salary": 8000,
    "city": "New york"
}

keys = ["name", "salary"]
new_dict = {k: sample_dict[k] for k in keys}

print("New dictionary:", new_dict)
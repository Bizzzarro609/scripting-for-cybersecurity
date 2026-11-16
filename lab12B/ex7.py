a = [2023, "setu", "Carlow"] 
b = ["kilkenny road", "Co Carlow"]

a.extend(b)
print(a)

a.insert(1, "R93 V960")
print(a)

a.pop()
print(a)

print(a.index("setu"))

print(a.count("setu"))

c = a.copy()
print("The copied list is: " , c)
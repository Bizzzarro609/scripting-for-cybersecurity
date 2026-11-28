# Q1 Create a frozenset with all English alphabets
alphabets = frozenset("abcdefghijklmnopqrstuvwxyz")

print("Q1: FROZENSET OF ENGLISH ALPHABETS")
print(alphabets)


# Q2 Create a dictionary where every two consecutive alphabets are keys
# and their ASCII code points are values
letters = "abcdefghijklmnopqrstuvwxyz"

dict1 = {
    (letters[i], letters[i+1]): (ord(letters[i]), ord(letters[i+1]))
    for i in range(len(letters) - 1)
}

print("\nQ2: DICTIONARY OF CONSECUTIVE ALPHABETS AND ASCII VALUES")
print(dict1)


# Q3 Create a dictionary using student name and student number as keys
# and students' marks in two different modules as values
students = {
    frozenset({"John", "C00012322"}): (84, 45),
    frozenset({"Mary", "C00012323"}): (76, 89),
    frozenset({"Peter", "C00012324"}): (91, 78)
}

print("\nQ3: STUDENT DETAILS AND MODULE MARKS")

for student, marks in students.items():
    print("Student:", student)
    print("Module marks:", marks)


# Q4 Sort each list inside a tuple
numbers = ([7, 5, 4], [0, 2, 3, -4], [7, 5, 4, 5])

result = tuple(sorted(lst) for lst in numbers)

print("\nQ4: SORTING EACH LIST INSIDE A TUPLE")

print("Original tuple:")
print(numbers)

print("\nSorted tuple:")
print(result)
a = 20
b = 30
c = 40
d = 50

num = int(input("Enter a number between 20 and 50: "))

if num < a or num > d:
    print("Number is outside the range of a and d!")

elif a <= num <= b:
    print("Number falls in range between a and b")

elif b < num <= c:
    print("Number falls in range between b and c")

elif c < num <= d:
    print("Number falls in range between c and d")
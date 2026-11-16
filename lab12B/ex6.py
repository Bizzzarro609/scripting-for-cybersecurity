a =  [789, -4, 10,20,30, 50,60, 80,23]

smallest = a[0]
largest = a[0]

for num in a:
    if num < smallest:
        smallest = num

    if num > largest:
        largest = num

print("The smallest number is: " , smallest)
print("The largest number is: " , largest)
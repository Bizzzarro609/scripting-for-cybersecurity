letters = list(input("Enter the letters: "))

def create_list(letters):
    count = 1
    list2 = []
    for letter in letters:
        if letter in "aeiouy":
            list2.append(count)
            count += 1
        else:
            list2.append(letter)
    return list2

list2 = create_list(letters)

print("Your entered letters: " , letters)
print("Updated list is: " , list2)


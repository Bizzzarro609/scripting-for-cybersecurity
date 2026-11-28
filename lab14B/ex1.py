
text = """Excavations in the 1990s demonstrated that the Rock was first settled in the 9th century when a hill fort or dún was constructed on the site. The first known settlement on the rock was Dun Masc, or Masc’s Fort, an early Christian settlement that was pillaged in 842 by the Vikings. In 845 the Vikings of Dublin attacked the site and the abbot of Terryglass, Aed son of Dub dá Chrích, was killed there.[3] There is no clear evidence of 10th–11th century occupation.

The castle was built in the second half of the 12th century.

When the Normans arrived in Ireland in the late 12th century, Dunamase became the most important Hiberno-Norman fortification in Laois. It was Dunamase where Dermot Mac Morrough, King of Leinster, brought the wife of O'Rourke, the King of Breifne, after kidnapping her. Enlisting the help of the O'Connor clan, the O'Rourkes and O'Connors drove MacMurrough from Dunamase and he fled Ireland. MacMurrough gave Dunamase and his daughter Aoife in marriage to the Norman conqueror Strongbow in 1170 as part of a deal to enlist his help to regain his lands. The Norman invasion of Ireland then followed when Strongbow accompanied MacMurrough, along with many men, to attack and regain MacMurrogh's lands"""

words = text.split()

# Create dictionary containing word positions
word_positions = {}

for position, word in enumerate(words, start=1):
    if word not in word_positions:
        word_positions[word] = ()

    word_positions[word] += (position,)

print("DICTIONARY OF WORD POSITIONS")
print(word_positions)


# Average position of the and in
average_the = sum(word_positions['the']) / len(word_positions['the'])

average_in = sum(word_positions['in']) / len(word_positions['in'])

print("\nAVERAGE WORD POSITIONS")
print("Average position of the:", average_the)
print("Average position of in:", average_in)


# Set of words with length greater than 4 and less then 7
set1 = {word for word in word_positions if len(word) > 4}

set2 = {word for word in word_positions if len(word) < 7}

print("\nSET 1 - WORDS WITH LENGTH GREATER THAN 4")
print(set1)

print("\nSET 2 - WORDS WITH LENGTH LESS THAN 7")
print(set2)


#Intersection with 2 sets
result = set1.intersection(set2)

print("\nINTERSECTION OF BOTH SETS")
print(result)


#Function that returns a list of words
def get_words(text):
    return text.split()

word_list = get_words(text)

print("\nLIST OF WORDS")
print(word_list)


#Function that returns a set of numbers
def get_numbers():
    return {1, 2, 3, 4, 5}

numbers = get_numbers()

print("\nSET OF NUMBERS")
print(numbers)


#Update the set with elements of the list
numbers.update(word_list)

print("\nUPDATED SET (NUMBERS AND WORDS)")
print(numbers)

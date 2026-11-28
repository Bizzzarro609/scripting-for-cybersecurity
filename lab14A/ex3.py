text = """The first Irish inter-county ploughing contest was held between County Wexford and County Kildare on 16 February 1931 in a 26-acre field at Coursetown in Athy in County Kildare. Since then, the National Ploughing Championships has expanded to over 800 acres with 1,700 exhibitors. It has been extended beyond displays relating to ploughing, farming and machinery and now includes a tented trade village, live entertainment and music, fashion shows, a craft village, cooking demonstrations, sheep dog trials, pony games and other activities. In 2014, the event attracted what was then a record of 279,500 visitors, rising to 281,000 in 2015, 283,000 in 2016 and 291,500 in 2017. The original mission statement for the National Ploughing Association, the body which organises the event, was set out as bringing 'the message of good ploughing to all parts of the country and to provide a pleasant and friendly place to meet and do business' """

words = text.split()

dict1 = {word: words.count(word) for word in words}

print("Word frequencies:")
print(dict1)

print("\nWords with frequency greater than 2:")

for key, value in dict1.items():
    if value > 2:
        print(key, ":", value)

dict2 = {key: value for key, value in dict1.items() if len(key) > 5}

print("\nWords with more than 5 characters:")
print(dict2)
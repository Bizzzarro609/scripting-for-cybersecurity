string = "The quick brown fox jumps over the lazy dog"
words = string.split()
print("List of words:")
print(words)

result = []
for word in words:
    if len(word) > 3:
        result.append(word)

print("Words longer than 3 characters: " , (result))
def count_words(text):
    counts = {}
    for w in text.lower().split():
        counts[w] = counts.get(w, 0) + 1
    return counts

print(count_words("The cat and the hat"))
print(count_words(""))

"""
{'the': 2, 'cat': 1, 'and': 1, 'hat': 1}
{}
"""

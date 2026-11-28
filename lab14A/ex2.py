dict1 = {5:25, 6:36, 7:49}

dict2 = {v: k for k, v in dict1.items()}

print(dict2)
import re

def find_ips(text):
    pattern = r"\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b"
    return re.findall(pattern, text)

log = ("Blocked 203.0.113.45 and 10.0.0.5, "
       "allowed 192.168.1.10.")
print(find_ips(log))
print(find_ips("no addresses here"))

"""
['203.0.113.45', '10.0.0.5', '192.168.1.10']
[]
"""

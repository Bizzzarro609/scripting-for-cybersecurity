# Practical Exam 2 — Solutions

---

## Section A

### Q1 · `double_all(numbers)`

Return a new list with every number multiplied by 2. Do not change the original list.

**Marking points:** returns a **list** (not printed) · builds a new list (original untouched) · handles the empty list

```python
def double_all(numbers):
    return [n * 2 for n in numbers]

print(double_all([1, 2, 3]))
print(double_all([-5, 0, 10]))
print(double_all([]))
```

```
[2, 4, 6]
[-10, 0, 20]
[]
```

---

### Q2 · `square_evens(numbers)`

Return a new list with the square of every even number, in the same order. Do not change the original list.

**Marking points:** filter with `n % 2 == 0` · square with `n * n` or `n ** 2` · negative evens count too · empty list returns `[]`

```python
def square_evens(numbers):
    return [n * n for n in numbers if n % 2 == 0]

print(square_evens([1, 2, 3, 4]))
print(square_evens([-2, 5, 6]))
print(square_evens([]))
```

```
[4, 16]
[4, 36]
[]
```

---

### Q3 · `unique_sorted(items)`

Return a new list of the items in ascending order, each value appearing once.

**Marking points:** `set()` removes duplicates · `sorted()` returns a new list · works for numbers and strings

```python
def unique_sorted(items):
    return sorted(set(items))

print(unique_sorted([3, 1, 3, 2, 1]))
print(unique_sorted(["b", "a", "b"]))
print(unique_sorted([]))
```

```
[1, 2, 3]
['a', 'b']
[]
```

---

### Q4 · `common_items(a, b)`

Return a sorted list of the values found in both `a` and `b`, each value once.

**Marking points:** convert both to sets · intersection with `&` · `sorted()` returns a list · no common values gives `[]`

```python
def common_items(a, b):
    return sorted(set(a) & set(b))

print(common_items([3, 1, 2, 3], [2, 3, 4]))
print(common_items(["ssh", "ftp"], ["http", "ssh"]))
print(common_items([1], []))
```

```
[2, 3]
['ssh']
[]
```

---

### Q5 · `is_palindrome(text)`

Return `True` if text reads the same both ways, ignoring case and spaces.

**Marking points:** lower-case first `.lower()` · remove spaces `.replace(" ", "")` · compare with the reverse `[::-1]` · empty string returns `True`

```python
def is_palindrome(text):
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]

print(is_palindrome("Level"))
print(is_palindrome("Never odd or even"))
print(is_palindrome("python"))
print(is_palindrome(""))
```

```
True
True
False
True
```

---

### Q6 · `is_anagram(a, b)`

Return `True` if `a` and `b` have exactly the same letters, ignoring case and spaces.

**Marking points:** clean both (`.lower()`, remove spaces) · compare `sorted(a) == sorted(b)` · same letters, same counts · two empty strings return `True`

```python
def is_anagram(a, b):
    a = a.lower().replace(" ", "")
    b = b.lower().replace(" ", "")
    return sorted(a) == sorted(b)

print(is_anagram("Listen", "Silent"))
print(is_anagram("Dormitory", "Dirty room"))
print(is_anagram("python", "typhoon"))
print(is_anagram("", ""))
```

```
True
True
False
True
```

---

### Q7 · `invert_dict(d)`

Return a new dict with keys and values swapped. All values are unique.

**Marking points:** loop over `d.items()` · value becomes key, key becomes value · returns a new dict

```python
def invert_dict(d):
    return {v: k for k, v in d.items()}

print(invert_dict({'a': 1, 'b': 2}))
print(invert_dict({'admin': 'S001', 'guest': 'S002'}))
print(invert_dict({}))
```

```
{1: 'a', 2: 'b'}
{'S001': 'admin', 'S002': 'guest'}
{}
```

---

### Q8 · `filter_by_value(d, threshold)`

Return a new dict that keeps only the items whose value is at least `threshold`.

**Marking points:** loop over `d.items()` · use `>=`, not `>` · original dict unchanged · returns a new dict

```python
def filter_by_value(d, threshold):
    return {k: v for k, v in d.items() if v >= threshold}

ports = {'ssh': 22, 'http': 80, 'https': 443}
print(filter_by_value(ports, 80))
print(filter_by_value({'a': 1}, 5))
print(filter_by_value({}, 0))
```

```
{'http': 80, 'https': 443}
{}
{}
```

---

### Q9 · `count_words(text)`

Return a dict mapping each word to its count. Lower-case first, split on whitespace.

**Marking points:** `.lower()` before counting · `.split()` with no argument · `counts.get(w, 0) + 1` · empty text gives `{}`

```python
def count_words(text):
    counts = {}
    for w in text.lower().split():
        counts[w] = counts.get(w, 0) + 1
    return counts

print(count_words("The cat and the hat"))
print(count_words(""))
```

```
{'the': 2, 'cat': 1, 'and': 1, 'hat': 1}
{}
```

---

### Q10 · `longest_word(text)`

Return the longest word, splitting on whitespace. On a tie, return the first. Empty text gives `""`.

**Marking points:** start with `best = ""` · replace only when `len(w) > len(best)` · strict `>` keeps the first on a tie · empty text returns `""`

```python
def longest_word(text):
    best = ""
    for w in text.split():
        if len(w) > len(best):
            best = w
    return best

print(longest_word("scan the network quickly"))
print(longest_word("cat dog"))
print(repr(longest_word("")))
```

```
network
cat
''
```

---

### Q11 · `two_sum(nums, target)`

Return the indices of the two numbers that add up to `target`. Never use the same element twice.

**Marking points:** remember each number's index in a dict · check for `target - n` before storing `n` · returns a list of two indices

```python
def two_sum(nums, target):
    seen = {}
    for i, n in enumerate(nums):
        if target - n in seen:
            return [seen[target - n], i]
        seen[n] = i

print(two_sum([2, 7, 11, 15], 9))
print(two_sum([3, 2, 4], 6))
print(two_sum([3, 3], 6))
```

```
[0, 1]
[1, 2]
[0, 1]
```

---

### Q12 · `max_profit(prices)`

Buy once and sell once on a later day. Return the largest profit, or 0 if none is possible.

**Marking points:** track the lowest price so far · profit = today − lowest so far · keep the best profit seen · falling prices give 0

```python
def max_profit(prices):
    best = 0
    lowest = float("inf")
    for p in prices:
        lowest = min(lowest, p)
        best = max(best, p - lowest)
    return best

print(max_profit([7, 1, 5, 3, 6, 4]))
print(max_profit([7, 6, 4, 3, 1]))
print(max_profit([2, 4, 1, 7]))
```

```
5
0
6
```

---

## Section B (10 marks each)

### Q13 · `read_blocklist(path)`

Return a set of the IP addresses in the file, skipping blank lines and `#` comments.

**Marking points:** `with open(..., encoding="utf-8")` · `.strip()` each line · skip blank and `#` lines · returns a **set**

```python
def read_blocklist(path):
    ips = set()
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#"):
                ips.add(line)
    return ips

print(read_blocklist("data/blocklist.txt"))
```

```
{'203.0.113.45', '198.51.100.7', '185.220.101.4', '192.0.2.99'}
```

---

### Q14 · `failed_ips(path)`

Each line is `date time STATUS user ip`. Return a set of IPs on `FAILED` lines, skipping blank and `#` lines.

**Marking points:** `.strip()` each line · skip blank and `#` lines · `.split()` into five fields · field 2 is the status, field 4 the IP

```python
def failed_ips(path):
    ips = set()
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split()
            if parts[2] == "FAILED":
                ips.add(parts[4])
    return ips

print(failed_ips("data/auth.log"))
```

```
{'203.0.113.45', '198.51.100.7', '185.220.101.4'}
```

---

### Q15 · `department_counts(path)`

Read `staff.csv` with the csv module and return a dict of department → number of staff.

**Marking points:** use `csv.DictReader` · header row is not counted · count with `.get(d, 0) + 1`

```python
import csv

def department_counts(path):
    counts = {}
    with open(path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            d = row["department"]
            counts[d] = counts.get(d, 0) + 1
    return counts

print(department_counts("data/staff.csv"))
```

```
{'IT': 3, 'Finance': 2, 'HR': 1, 'Security': 2}
```

---

### Q16 · `failed_per_user(path)`

Read `logins.csv` with the csv module. Return a dict of user → number of `FAILED` logins.

**Marking points:** use `csv.DictReader` · count only `status == "FAILED"` · users with no failures left out

```python
import csv

def failed_per_user(path):
    counts = {}
    with open(path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            if row["status"] == "FAILED":
                u = row["user"]
                counts[u] = counts.get(u, 0) + 1
    return counts

print(failed_per_user("data/logins.csv"))
```

```
{'admin': 3, 'root': 1, 'bob': 1}
```

---

## Section C (10 marks each)

### Q17 · `find_ips(text)`

Return a list of every IPv4 address in text, in order. Four groups of 1–3 digits joined by dots.

**Marking points:** `\d{1,3}` for each group · escape the dot `\.` · `re.findall` keeps the order · no groups in the pattern

```python
import re

def find_ips(text):
    pattern = r"\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b"
    return re.findall(pattern, text)

log = ("Blocked 203.0.113.45 and 10.0.0.5, "
       "allowed 192.168.1.10.")
print(find_ips(log))
print(find_ips("no addresses here"))
```

```
['203.0.113.45', '10.0.0.5', '192.168.1.10']
[]
```

---

### Q18 · `find_emails(text)`

Return a list of every email address in text, in order. Name of letters, digits, `_` or `.` then `@` then a dotted domain.

**Marking points:** `[\w.]+` before the `@` · domain `\w+(?:\.\w+)+` · `(?:...)` so findall returns whole matches · no match gives `[]`

```python
import re

def find_emails(text):
    pattern = r"[\w.]+@\w+(?:\.\w+)+"
    return re.findall(pattern, text)

msg = "Contact first.last@setu.ie or admin@example.com today."
print(find_emails(msg))
print(find_emails("no email here"))
```

```
['first.last@setu.ie', 'admin@example.com']
[]
```

---

### Q19 · `to_iso_date(text)`

If the whole string is `dd/mm/yyyy`, return `yyyy-mm-dd`; otherwise return `None`. Use regex groups.

**Marking points:** `re.fullmatch` checks the whole string · exactly two digits `\d{2}` · three groups: day, month, year · return `None` on no match

```python
import re

def to_iso_date(text):
    m = re.fullmatch(r"(\d{2})/(\d{2})/(\d{4})", text)
    if m is None:
        return None
    day, month, year = m.groups()
    return f"{year}-{month}-{day}"

print(to_iso_date("03/11/2026"))
print(to_iso_date("2026-11-02"))
print(to_iso_date("3/11/2026"))
```

```
2026-11-03
None
None
```

---

### Q20 · `parse_login(line)`

If the whole string is `user=<name> ip=<IPv4>`, return `(name, ip)`; otherwise `None`. Use regex groups.

**Marking points:** `re.fullmatch` checks the whole line · group 1 `(\w+)` for the name · group 2 the IPv4 address · return a **tuple** or `None`

```python
import re

def parse_login(line):
    pattern = r"user=(\w+) ip=(\d{1,3}(?:\.\d{1,3}){3})"
    m = re.fullmatch(pattern, line)
    if m is None:
        return None
    return m.groups()

print(parse_login("user=alice ip=10.0.0.5"))
print(parse_login("user=bob"))
print(parse_login("user=eve ip=10.0.0.5 extra"))
```

```
('alice', '10.0.0.5')
None
None
```

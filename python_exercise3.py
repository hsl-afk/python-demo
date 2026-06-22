sentences = [
    "My name is Ram",
    "He is a good person",
    "You should be careful while coding",
    "He can do better",
    "The person is mysterious",
    "Jay Shree Ram",
    "It is my pen."
]
splitted = []
for sentence in sentences:
    show = sentence.split(" ")
    splitted.append(show)

print(splitted)

print("=="*80)
print("=="*80)

num_count = {}
needed = []
for i in sentences:
    needed += i.split(" ")
    
for word in needed:
    if word not in num_count:
        num_count[word] = 0
    num_count[word] += 1
    
print(num_count)
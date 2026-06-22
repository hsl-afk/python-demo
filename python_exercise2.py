from collections import Counter
names = ['Smith', 'Johnson', 'Williams', 'Jones', 'Brown', 'Davis', 'Miller', 'Wilson','Moore', 'Taylor', 'Anderson', 'Thomas', 'Jackson', 'White']
print(names)

name_length = [len(name) for name in names]
print(name_length)

len_grp = {}
for name in names:
    if len(name) not in len_grp:
        len_grp[len(name)] = []
    len_grp[len(name)].append(name)
    
sorted_dict = dict(sorted(len_grp.items()))

print("=="*80)
print("=="*80)

print("The three most frequent name lenghts are:")
keys = [keys for keys in sorted_dict]

for i in range(0,3):
    print(len(sorted_dict[keys[i]]),"names of length",keys[i],":",sorted_dict[keys[i]])
    
print("=="*80)
print("=="*80)
for i in range (1,4):
    print(len(sorted_dict[keys[i]]),"names of length",keys[i],":",sorted_dict[keys[i]])
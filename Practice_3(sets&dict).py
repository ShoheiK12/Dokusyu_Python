# Sets:
# Store non-duplicate items, very fast access vs Lists,
# Math Set ops(union, intersect), Sets are unordered
sets = {'Suzuki', 'Sato', 'Tanaka', 'Yamamoto'}
print(sets)
sets2 = set (['Yamada', 'Hayashi', 'Honta', 'Yamada'])
print(sets2)
sets3 = {'Suzuki', 'Yamada', frozenset(['Yamada', 'Kobayashi'])}
print(sets3)
print("@@@@@@@@@@@@@@@@@@@@")
sets = {'Suzuki', 'Sato', 'Tanaka', 'Yamamoto'}
sets.add('Ito')
sets.add('Tanaka')
print(sets)
sets.remove('Yamamoto')
for item in sets:
    print(item)
# pop in sets: pop random item from sets
print(sets.pop())
print(sets)
sets.clear()
print(sets)
print("@@@@@@@@@@@@@@@@@@@@")
sets1 = {15, 25, 37, 20}
sets2 = {10, 13, 32}
sets3 = {25, 37}

print(10 in sets1)
print(10 not in sets1)
print(sets3.issubset(sets1))
print(sets3 <= sets1)
print(sets1.issuperset(sets3))
print(sets1 >= sets3)
print(sets1.isdisjoint(sets2))
print(sets1.isdisjoint(sets3))

print("@@@@@@@@@@@@@@@@@@@@")
"""
Mathematical set operations:
intersection (AND): set1 & set2
union (OR): set1 | set2
symmetric difference (XOR): set1 ^ set2 difference (in set1 but not set2): set1 - set2
subset (set2 contains set1): set1 <= set2
superset (set1 contains set2): set1 >= set2
"""

s1 = {1,2,3}
s2 = {3,4,5}

print(s1 & s2)
print(s1 | s2)
print(s1 ^s2)
print(s1 - s2)
print(s1 <= s2)
print(s1 >= s2)

print("@@@@@@@@@@@@@@@@@@@@")
sets1 = {1, 20, 30, 60, 10, 15}
sets2 = {10, 15, 30}
sets3 = {20, 40, 60}

print(sets1.union(sets2))
print(sets1.union(sets2, sets3))
print(sets1.intersection(sets2))
print(sets1.intersection(sets2, sets3))
print(sets1.difference(sets3))
print(sets1.difference(sets2, sets3))
print(sets1.symmetric_difference(sets3))

print("@@@@@@@@@@@@@@@@@@@@")
data = [15.2, 15.1, 4.8, 5.8, 9.8, -1.0]
data2 = {int(i) for i in data if i > 0}
print(data2)

print("@@@@@@@@@@@@@@@@@@@@")
d1 = {'red': '赤', 'white': '白', 'yellow': '黄'}
print(d1)
d2 = {}
print(d2)
d3 = dict(red='赤', white='白', yellow='黄')
print(d3)
d4 = dict([('red', '赤'), ('white', '白'), ('yellow', '黄')])
print(d4)
d5 = dict({'red': '赤', 'white': '白', 'yellow': '黄'})
print(d5)
d6 = dict({'red': '赤', 'white': '白', 'yellow': '黄'}, white='しろ', black='黒')
print(d6)
d7 = dict(zip(['red','white','yellow'], ['赤','白','黄']))
print(d7)
print("@@@@@@@@@@@@@@@@@@@@")
d = {'apple': 'りんご', 'orange': 'みかん', 'melon': 'メロン'}
d['apple'] = '林檎'
d['strawberry'] = 'いちご'
print(d.setdefault('apple', '○'))
print(d.setdefault('watermelon', '○'))
print(d)
print("@@@@@@@@@@@@@@@@@@@@")
d1 = {'apple': 'りんご', 'orange': 'みかん'}
d2 = {'melon': 'メロン', 'orange': '蜜柑'}
d1.update(d2)
print(d1)
d1.update(strawberry='いちご', watermelon='すいか')
print(d1)
d1.update([('pear', 'なし'), ('grape', 'ぶどう')])
print(d1)
print("@@@@@@@@@@@@@@@@@@@@")
d = {'apple': 'りんご', 'orange': 'みかん', 'melon': 'メロン'}
# print(d['pear']) -> error(KeyError)
print(d.get('pear', '×'))
print(d.pop('melon', '×'))
print(d.popitem())
print(d)
print("@@@@@@@@@@@@@@@@@@@@")
d = {'apple': 'りんご', 'orange': 'みかん', 'melon': 'メロン'}
print('orange' in d)
print('pear' in d)
print("@@@@@@@@@@@@@@@@@@@@")
d = {'apple': 'りんご', 'orange': 'みかん', 'melon': 'メロン'}
del d['orange']
print(d)
d.clear()
print(d)
print("@@@@@@@@@@@@@@@@@@@@")
d = {'apple': 'りんご', 'orange': 'みかん', 'melon': 'メロン'}
# display items in d
for item in d.items():
    print(item)
for key, value in d.items():
    print(key, ':', value)
# display keys in d
for key in d.keys():
    print(key)
# display values in d
for value in d.values():
    print(value)
print("@@@@@@@@@@@@@@@@@@@@")
values = d.values()
d['apple'] = '林檎'
for value in values:
    print(value)
print("@@@@@@@@@@@@@@@@@@@@")
# Find common keys between d1 and d2
d1 = {'apple': 'りんご', 'orange': 'みかん', 'melon': 'メロン'}
d2 = {'grape': 'ぶどう', 'orange': '蜜柑', 'pear': 'なし', 'apple': '林檎'}
print(d1.keys() & d2.keys())
print("@@@@@@@@@@@@@@@@@@@@")
data = ['A', 'B', 'C', 'B', 'E', 'A', 'G']
result = {}

for key in data:
    if key in result:
        result[key] += 1
    else:
        result[key] = 1
print(result)
print("@@@@@@@@@@@@@@@@@@@@")
import collections
data = ['A', 'B', 'C', 'B', 'E', 'A', 'G']
result = collections.defaultdict(int)

for key in data:
    result[key] += 1

print(result)
print("@@@@@@@@@@@@@@@@@@@@")
d = {'apple': 'りんご', 'orange': 'みかん', 'melon': 'メロン'}
result = {value: key for key, value in d.items()}
print(result)
data = ['apple', 'orange', 'melon', 'pear', 'olive']
result = {item[0]: item for item in data}
print(result)
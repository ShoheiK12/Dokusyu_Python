data = ["a", "b","c", "d", "e", "f", "g", "h", "i", "j"]
print(data[2:5])
print(data[2:])
print(data[:5])
print(data[:])
print(data[-7:])
print(data[-7:-5])
print(data[::2])
print(data[1::2])
print(data[::-1])
print("@@@@@@@@@@@@@@@@@@@@")
data_b = ['Tom','John','Mike']
data_b.append('Mary')
print(data_b)
data_b.insert(0,'Jim')
data_b.insert(-1, 'Kate')
print(data_b)
print(data_b.pop(0))
print(data_b.pop())
print(data_b)
print("@@@@@@@@@@@@@@@@@@@@")
# LIFO (Last In First Out)
data_b2 = []
data_b2.append(10)
data_b2.append(15)
data_b2.append(30)
print(data_b2)
print(data_b2.pop())
print(data_b2)
print("@@@@@@@@@@@@@@@@@@@@")
data_c = ['Suzuki', 'Tanaka', 'Inoue', 'Kato', 'Tanaka', 'Kawano']
data_c.remove('Tanaka')
print(data_c)
data_c.clear()
print(data_c)
print("@@@@@@@@@@@@@@@@@@@@")
data_d = ['Suzuki', 'Tanaka', 'Inoue', 'Kato', 'Tanaka', 'Kawano']
data_f = [element for element in data_d if element != 'Tanaka']
print(data_f)
print("@@@@@@@@@@@@@@@@@@@@")
data_e = ['a','b','c','d','e']
data_e[1:3] = ['1','2','3'] # replace index 1 and 2
print(data_e)
data_e[2:4] = []
print(data_e) # = del data[2:4]
data_e[1:1] = ['1', '2', '3']
print(data_e)
print("@@@@@@@@@@@@@@@@@@@@")
data_f = ["a", "b","c", "d", "e", "f", "g", "a", "b"]
print(data_f.index('a'))
print(data_f.index('a', 4))
# print(data_f.index('a', 4, 7)) -> error ('a' is not in list)
print(data_f.index('a', -4, -1))
print('h' in data_f)
print('h' not in data_f)
print("@@@@@@@@@@@@@@@@@@@@")
data_g = data_f.copy()
print(data_g)
print(data_f == data_g)
print(data_f is data_g)
data_h = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]
data_h2 = data_h.copy()
data_h2[0][0] = 1000
print(data_h)
print(data_h2)
print("@@@@@@@@@@@@@@@@@@@@")
data_i = ['a','b','c']
data_i2 = ['d','e']
print(data_i + data_i2)
print(data_i * 3)
data_i.extend(['d','e'])
print(data_i)
data_i.append(['f', 'g'])
print(data_i)
print("@@@@@@@@@@@@@@@@@@@@")
data_j = ['panda', 'rabbit', 'koala', 'tiger']
data_j.reverse()
print(data_j)
data_j2 = reversed(data_j)
print(list(data_j2))
print("@@@@@@@@@@@@@@@@@@@@")
data_k = ['panda', 'rabbit', 'koala', 'tiger']
data_k2 = [205, 13, 78, 50]
data_k3 = ['panda', 15, 'koala']
# sort: sort the list in place
# <-> sorted(x): returns a new sorted list without changing the original list x.
# x.sort() puts the items of x in sorted order (sorts in place)
data_k.sort()
print(data_k)
data_k2.sort()
print(data_k2)
# data_k3.sort() -> error
print(data_k3)
data_k.sort(reverse=True) # reverse=True: descending order
print(data_k)
print("@@@@@@@@@@@@@@@@@@@@")
data_l = ["sakura", "rose", "tulip", "sunflower"]
data_l.sort(key=lambda x: len(x))
print(data_l)
title = ['Bucho', 'Kacho', 'Kakaricho', 'Syunin']
data_l2 = [
    {'name': 'Yamada', 'position' : 'Syunin'},
    {'name': 'Suzuki', 'position' : 'Bucho'},
    {'name': 'Tanaka', 'position' : 'Kacho'},
    {'name': 'Sato', 'position' : 'Kakaricho'}
]
data_l2.sort(key=lambda x: title.index(x['position']))
print(data_l2)
print("@@@@@@@@@@@@@@@@@@@@")
import bisect
data_m = [108, 12, 9, 57, 63, 30]
data_m.sort()
print(data_m)
bisect.insort(data_m, 43) # when using bisect module, sort must be done in advance.
print(data_m)
bisect.insort(data_m, 12)
print(data_m)
print("@@@@@@@@@@@@@@@@@@@@")
data_n = ['panda', 'rabbit', 'koala', 'tiger']

for index, value in enumerate(data_n):
    print(index, ':', value)
print("@@@@@@@@@@@@@@@@@@@@")
data_n2 = ['ぱんだ', 'うさぎ', 'こあら', 'とら']
data_n3 = ['panda', 'rabbit', 'koala']

for d1,d2 in zip(data_n2, data_n3):
    print(d1, '=', d2)
print("@@@@@@@@@@@@@@@@@@@@")
print(all([False, True, False]))
print(any([False, True, False]))
print(not any([False, False, False]))
print(any(['abc','','']))
print(any(['', '', '']))
print(all((True, True, False)))
data_o = ['さざんか', 'ほうせんか', 'バラ', 'さくら']
print(any([len(str) > 4 for str in data_o]))
print("@@@@@@@@@@@@@@@@@@@@")
data_p = [1,3,5]
result = map(lambda v:v * v, data_p)
print(list(result))
# def map_func(v):
#     return v * v
# result = map(map_func, data_p) -> same result as above
data_p2 = [1,3,5]
data_p3 = [2,7,10]

result = map(lambda v1, v2: v1 * v2, data_p2, data_p3)
print(list(result))
print("@@@@@@@@@@@@@@@@@@@@")
data_q = [
    'フレンチブルドッグ',
    'ヨークシャーテリア',
    'ダックスフント',
    'ポメラニアン',
    'コーギー'
]

result = filter(lambda v: len(v) < 8, data_q)
print(list(result))
result2 = [x for x in data_q if len(x) < 8]
print(result2)
print("@@@@@@@@@@@@@@@@@@@@")
import functools
data_r = [2,4,6,8]
multi = functools.reduce(lambda result, x: result * x, data_r)
print(multi)
print(result2)
print("@@@@@@@@@@@@@@@@@@@@")
# FIFO (First In First Out)
import collections
# Queue
data_s = collections.deque()
data_s.append(10)
data_s.append(15)
data_s.append(30)
print(data_s)
print(data_s.popleft())
print(data_s)
print("@@@@@@@@@@@@@@@@@@@@")
# Stack
data_s2 = collections.deque()
data_s2.append(10)
data_s2.append(15)
data_s2.append(30)
print(data_s2)
print(data_s2.pop())
print(data_s2)
print("@@@@@@@@@@@@@@@@@@@@")
# Tuple
t1 = (1, 'Yamada', '1910-12-04')
print(t1)
t2 = ()
print(t2)
t3 = ('Suzuki',)
t3_2 = ('Suzuki') # despite only one element tuple, it is not regarded as tuple without ",".
print(t3)
print(t3_2)
t4 = tuple([1,2,3])
print(t4)
t5 = ([1,2], 3) # a tuple where the first item is a list
del(t5[0][1]) # delete the 2
print(t5) # the list within tuple is mutable even though tuple is immutable.
t5 += (4,) # concatenating two tuples works
print(t5)
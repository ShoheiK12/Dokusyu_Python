data = [15,43,7,59,98]
data2 = [i * 2 for i in data]
print(data2)
print("@@@@@@@@@@@@@@@@@@@@")
data = [15,43,7,59,98]
data2 = [i for i in data if i < 50]
print(data2)
print("@@@@@@@@@@@@@@@@@@@@")
for i in range(1,10):
    for j in range(1,10):
        result = i * j
        print(result, end = ' ')
    print()
print("@@@@@@@@@@@@@@@@@@@@")
for i in range(1,10):
    for j in range(1,10):
        result = i * j
        if result > 50:
            break
        print(result, end = ' ')
    print()
print("@@@@@@@@@@@@@@@@@@@@")
flag = False
for i in range(1,10):
    for j in range(1,10):
        result = i * j
        if result > 50:
            flag = True
            break
        print(result, end = ' ')
    print()
    # If flag = True, break outer loop
    if flag:
        break
print("@@@@@@@@@@@@@@@@@@@@")
sum = 0

for i in range(1,101):
    if i % 2 != 0:
        continue
    sum += i
print("The sum is", sum)
print("@@@@@@@@@@@@@@@@@@@@")
i = 0
sum = 0

while i <= 100:
    i += 1
    if i % 2 != 0:
        continue
    sum += i
print("The sum is", sum)
# print("@@@@@@@@@@@@@@@@@@@@")
# try:
#     num = input('Enter number:')
#     print('If the number is doubled...', float(num) * 2)
# except ValueError as ex:
#     print("Error:", ex)
# print("@@@@@@@@@@@@@@@@@@@@")
# while True:
#     try:
#         num = input('Enter number:')
#         print('If the number is doubled...', float(num) * 2)
#     except ValueError:
#         print("ValueError")
#     else:
#         break
print("@@@@@@@@@@@@@@@@@@@@")
import calendar
print(calendar.month(2020,6,5))
print("@@@@@@@@@@@@@@@@@@@@")
calendar.setfirstweekday(6)
print(calendar.month(2020,6,5))
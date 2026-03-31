# import datetime
#
# file = open('./access.log', 'a', encoding='UTF-8')
# file.write(f'{datetime.datetime.now()}\n')
# file.close()
# print('現在時刻をファイルに保存しました。')

# with open('./sample.txt', 'r', encoding='UTF-8') as file:
#     data = file.read()
# print(data)

# with open('./sample.txt', 'r', encoding='UTF-8') as file:
#      data = file.readlines()
# # Display contents
# for line in data:
#     print(line, end='')

# with open('./sample.txt', 'r', encoding='UTF-8') as file:
#     for line in file:
#         print(line, end='')

# with open('./sample.txt', 'r', encoding='UTF-8', newline='\n') as file:
#     file.seek(6)
#     for line in file:
#         print(line, end='')

# import csv
#
# with open('./data.tsv', encoding='UTF-8') as file:
#     for row in csv.reader(file, delimeter='\t'):
#         for cell in row:
#             print(cell)
#         print('--------------------')

# import csv
#
# data = [
#     [101,'山田太郎','090-1111-2222'],
#     [102,'鈴木次郎','080-3333-4444'],
#     [103,'佐藤花子','070-5555-6666'],
# ]
#
# with open('./member.tsv', 'w', newline='', encoding='UTF-8') as file:
#     writer = csv.writer(file, delimiter='\t', quoting=csv.QUOTE_ALL)
#     writer.writerows(data)


# import pickle
# import book
#
# b = book.Book('978-4-7981-5382-7', '独習Python', 3600)
#
# with open('./book.bin', 'wb') as file:
#     pickle.dump(b, file)

import datetime
import os

PATH = './'
for f in os.listdir(PATH):
    p = os.path.join(PATH, f)

    print(p)
    print('フォルダー' if os.path.isdir(p) else 'ファイル')
    print(datetime.datetime.fromtimestamp(os.path.getatime(p)))
    print(os.path.getsize(p), 'byte')
    print('---------')

for path, dirs, files in os.walk('./'):
    print(path)
    print(dirs)
    print(files)
    print('---------')

# os.makedirs('./sub/gsub')
# input('Hit any keys...')
# os.renames('./sub/gsub', './copy/gchild')
# input('Hit any keys...')
# os.removedirs('./copy/gchild')

# import shutill
#
# shutill.copytree(
#     './doc', './data',
#     ignore=shutill.ignore_patterns('*.dat', '*.log')
# )
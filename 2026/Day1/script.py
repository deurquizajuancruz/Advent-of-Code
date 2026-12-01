from sys import stdin

line = stdin.readline()
dictionary = {}
while line:
    id = int(line)
    if not id in dictionary.keys():
        dictionary[id] = 1
    else:
        dictionary[id] += 1
    line = stdin.readline()


asc = {k: v for k, v in sorted(dictionary.items(), key=lambda item: item[1])}
minus_one = list(asc)[-1]
minus_two = list(asc)[-2]
minus_three = list(asc)[-3]
print(minus_one * minus_two * minus_three)
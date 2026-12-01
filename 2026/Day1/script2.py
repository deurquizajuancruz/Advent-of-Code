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
one = list(asc)[0]
two = list(asc)[1]
three = list(asc)[2]
print(one * two * three)
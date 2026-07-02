def countDuplicates(name, price, weight):
    count = 0

    for i in range(len(name)):
        for j in range(i + 1, len(name)):
            if name[i] == name[j] and price[i] == price[j] and weight[i] == weight[j]:
                count = count + 1
                break

    return count


n = int(input())

name = []
for i in range(n):
    name.append(input())

price = []
for i in range(n):
    price.append(int(input()))

weight = []
for i in range(n):
    weight.append(int(input()))

print(countDuplicates(name, price, weight))

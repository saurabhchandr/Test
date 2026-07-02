def getMaxProfit(pnl, k):
    maximum = pnl[0]

    for i in range(len(pnl)):
        total = 0

        for j in range(i, i + k):
            if j < len(pnl):
                total = total + pnl[j]

                if total > maximum:
                    maximum = total

    return maximum


n = int(input())

pnl = list(map(int, input().split()))

k = int(input())

print(getMaxProfit(pnl, k))

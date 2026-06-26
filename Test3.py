def getMaxProfit(pnl, k):
    ans = float('-inf')

    for i in range(len(pnl)):
        s = 0
        for j in range(i, min(i + k, len(pnl))):
            s += pnl[j]
            if s > ans:
                ans = s

    return ans


n = int(input())
pnl = list(map(int, input().split()))
k = int(input())

print(getMaxProfit(pnl, k))
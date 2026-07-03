#品質の重さと価格
weights = [4, 8, 3, 5, 9, 2, 3, 1, 5, 2, 4, 2, 7, 10, 3, 13, 11, 8]
values = [6, 12, 4, 3, 7, 1, 3, 2, 7, 3, 4, 2, 10, 13, 5, 16, 14, 9]
capacity = 45

n = len(weights)

# dp[i][w] = i番目までの品物で容量wの時の最大価格
dp = [[0] * (capacity + 1) for i in range(n + 1)]

# DPテーブルに記録する
for i in range(1, n + 1):
    for w in range(capacity + 1):
        if weights[i - 1] <= w:
            dp[i][w] = max(
                dp[i - 1][w],
                dp[i - 1][w - weights[i - 1]] + values[i - 1]
            )
        else:
            dp[i][w] = dp[i - 1][w]

# 選んだ品物の復元
selected = []
w = capacity
for i in range(n, 0, -1):
    if dp[i][w] != dp[i -1][w]:
        selected.append(i)
        w -= weights[i - 1]

selected.reverse()

print("最大価格:", dp[n][capacity])
print("選んだ品物:", selected)
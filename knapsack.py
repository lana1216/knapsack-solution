def knapsack(weights, values, capacity):
    n = len(values)
    # DPテーブルの初期化 (行: 品物数 + 1, 列: 容量 + 1)
    # dp[i][w] は、i番目までの品物を使い、容量がwの時の最大価値を表す
    dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(1, capacity + 1):
            # i番目の品物がナップサックの許容量wを超える場合
            if weights[i-1] > w:
                dp[i][w] = dp[i-1][w]
            else:
                # i番目の品物を「入れない場合」と「入れる場合」の最大値を比較
                dp[i][w] = max(dp[i-1][w], dp[i-1][w - weights[i-1]] + values[i-1])

    return dp[n][capacity]

# --- 実行例 ---
# 品物の重さ
weights = [2, 3, 4, 7]
# 品物の価値
values = [3, 4, 5, 8]
# ナップサックの容量
capacity = 7

max_value = knapsack(weights, values, capacity)
print(f"最大価値: {max_value}")

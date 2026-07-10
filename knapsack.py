#品質の重さと価格
weights = [4, 8, 3, 5, 9, 2, 3, 1, 5, 2, 4, 2, 7, 10, 3, 13, 11, 8]
values = [6, 12, 4, 3, 7, 1, 3, 2, 7, 3, 4, 2, 10, 13, 5, 16, 14, 9]
#ナップサックの容量
capacity = 45

#品物の個数
n = len(weights)

#現在の最大価格と組み合わせ
best_value = 0
best_items = []

#全ての組み合わせを調べる
for bit in range(1 << n):
    total_weight = 0
    total_value = 0
    items = []

    for i in range(n):
        if bit & (1 << i):
            total_weight += weights[i]
            total_value += values[i]
            items.append(i + 1)

    if total_weight <= capacity and total_value > best_value:
        best_value = total_value
        best_items = items

print("選ぶ品物:", best_items)
print("最大価格:", best_value)
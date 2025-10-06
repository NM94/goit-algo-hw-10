def find_coins_greedy(amount):
    if amount < 0:
        raise ValueError("Сума не може бути від'ємною")
    coins = [50, 25, 10, 5, 2, 1]  
    result = {}
    for coin in coins:
        if amount >= coin:
            count = amount // coin  
            result[coin] = count
            amount -= coin * count  
    return result


print(find_coins_greedy(113))


def find_min_coins(amount):
    if amount < 0:
        raise ValueError("Сума не може бути від'ємною")
    coins = [50, 25, 10, 5, 2, 1]
    dp = [float('inf')] * (amount + 1)
    prev = [-1] * (amount + 1)
    dp[0] = 0  
    
    for i in range(1, amount + 1):
        for coin in coins:
            if i - coin >= 0 and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                prev[i] = coin

    result = {}
    i = amount
    while i > 0:
        coin = prev[i]
        if coin == -1:
            return {}
        result[coin] = result.get(coin, 0) + 1
        i -= coin
    return dict(sorted(result.items()))
    

print(find_min_coins(113))

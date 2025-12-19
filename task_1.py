#
#
#
import time

#
#
#


def find_coins_greedy(amount):
    coins = [50, 25, 10, 5, 2, 1]
    result = {}

    for coin in coins:
        if amount >= coin:
            count = amount // coin
            amount = amount % coin
            if count > 0:
                result[coin] = count

    return result


def find_min_coins(amount):
    coins = [50, 25, 10, 5, 2, 1]

    # min_coins[i] зберігає мінімальну кількість монет для суми
    min_coins = [float("inf")] * (amount + 1)
    min_coins[0] = 0

    # last_coin[i] зберігає останню монету для суми
    last_coin = [0] * (amount + 1)

    for s in range(1, amount + 1):
        for coin in coins:
            if s >= coin:

                # Якщо поточна монета дає кращий результат
                if min_coins[s - coin] + 1 < min_coins[s]:
                    min_coins[s] = min_coins[s - coin] + 1
                    last_coin[s] = coin

    # Відновлюємо словник з списку last_coin
    result = {}
    current_sum = amount
    while current_sum > 0:
        coin = last_coin[current_sum]
        if coin in result:
            result[coin] += 1
        else:
            result[coin] = 1
        current_sum -= coin

    return result


def main():
    amount = 178
    print(f"Сума: {amount}")
    print(f"Жадібний алгоритм: {find_coins_greedy(amount)}")
    print(f"Динамічний алгоритм: {find_min_coins(amount)}")
    print("-" * 15)

    big_amount = 20000
    print(f"Тест на сумі: {big_amount}")

    start = time.time()
    find_coins_greedy(big_amount)
    print(f"Жадібний алгоритм: {time.time() - start:.6f} sec")

    start = time.time()
    find_min_coins(big_amount)
    print(f"Динамічний алгоритм: {time.time() - start:.6f} sec")


if __name__ == "__main__":
    main()

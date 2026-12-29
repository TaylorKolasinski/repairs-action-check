def total(prices):
    return sum(prices)


def discounted(prices, share):
    return total(prices) * (1 - share)

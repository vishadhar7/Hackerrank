# %%
def rotateLeft(d, arr):
    n = len(arr)
    d = d % n
    return arr[d:] + arr[:d]

# %%
def maximumToys(prices, k):
    prices.sort()
    toy_count = 0
    current_spent = 0
    for price in prices:
        if current_spent + price <= k:
            current_spent += price
            toy_count += 1
        else:
            break
    return toy_count

# %%
def miniMaxSum(arr):
    total_sum = sum(arr)
    min_val = min(arr)
    max_val = max(arr)
    min_sum = total_sum - max_val
    max_sum = total_sum - min_val
    print(f"{min_sum} {max_sum}")



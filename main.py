def is_subsequence(S_prime, S):
    it = iter(S)
    return all(item in it for item in S_prime)

S = ["Amazon", "Yahoo", "eBay", "Yahoo", "Yahoo", "Oracle"]
S_prime = ["Yahoo", "eBay", "Yahoo", "Oracle"]
print(is_subsequence(S_prime, S))  # True

S_prime = ["Yahoo", "Oracle", "eBay"]
print(is_subsequence(S_prime, S))  # False

print(is_subsequence(S, S))  # True

print(is_subsequence([], S))  # True

print(is_subsequence([1, 2, 3], [1, 2]))  # False

print(is_subsequence([1, 1, 2], [1, 2, 1, 2]))  # True

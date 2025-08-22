def nice_pairs(a, k):
    count = 0
    n = len(a)
    for i in range(n):
        for j in range(i+1, n):
            if (a[i] + a[j]) % k == 0:
                count += 1
    return count

print(nice_pairs([1,2,3,4,5], 3)) 

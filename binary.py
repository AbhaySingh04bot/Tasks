def min_flips(s):
    alt1 = "".join("01"[i%2] for i in range(len(s)))  # 0101...
    alt2 = "".join("10"[i%2] for i in range(len(s)))  # 1010...
    flips1 = sum(s[i]!=alt1[i] for i in range(len(s)))
    flips2 = sum(s[i]!=alt2[i] for i in range(len(s)))
    return min(flips1, flips2)

print(min_flips("1001"))  

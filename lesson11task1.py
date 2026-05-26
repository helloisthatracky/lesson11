def fact(n):
    ret = 1
    for i in range(1,n+1):
        ret *= i
    return ret
result = []
for i in range(6,0,-1):
    result.append(fact(i))
print(result)
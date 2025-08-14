
L = [3,6,7,8,2,1]
result = []
for i in range(len(L)):
    next_i = i + 1
    while (next_i < len(L)):
        if (L[next_i]>L[i]):
            result.append(L[next_i])
            break
        next_i += 1
    else:
        result.append(-1)
print(result)

# i=1
# while (i<=10):
#     print(i)
#     if (i == 5):
#         break
#     i += 1
# else:
#     print("inside else")
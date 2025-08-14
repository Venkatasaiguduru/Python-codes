def josephus_problem(n,k):
    queue = list(range(1,n+1))
    idx = 0
    while len(queue) > 1:
        idx = (idx + k -1)% len(queue)
        queue.pop(idx)
    return queue

n = int(input("Enter the people(n):"))
k = int(input("k:"))
print("Survivor",josephus_problem(n,k))
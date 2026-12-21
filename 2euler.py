#this is my second problem of euler project
fibonaci_list = []
def fibo():
    a = 1
    b = 2
    while a < 4000000:
        a += b
        b +=a
        fibonaci_list.extend([a, b])
fibo()
print(fibonaci_list)
total = 0
for num in fibonaci_list:

    if num%2 == 0:
        total += num
    else:
        continue

print(total)

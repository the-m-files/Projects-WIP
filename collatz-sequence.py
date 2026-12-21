def calc_next_n(n):
    if n%2 == 0:
        n = n/2
    else:
        n = (n*3)+1
    if n == 1:
        print(n)
        return "STOP"
    return n

ask_for_n = int(input("enter starting number"))
n = calc_next_n(ask_for_n)
print(n)
while True:
    if calc_next_n(n) != "STOP":
        n = calc_next_n(n)
        print(n)
    else:
        break


#this is my frist attempt of solving a euler project

number = int(input("enter the number: "))

multiples = []
def find_multiples(number):
    for i in range(number):
        if i%3 == 0 or i%5 == 0:
            multiples.append(i)
        else:
            continue
    return sum(multiples)

print(find_multiples(number))
            

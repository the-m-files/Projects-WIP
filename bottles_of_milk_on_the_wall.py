bottles = 99
stanza = str(bottles) + " bottles of milk on the wall,\n" + str(bottles) +  " bottles of milk,\n" "Take one down, pass it around,\n" + str(bottles) + " bottles of milk on the wall,\n"
print(stanza)

while   bottles > 1:
    bottles = bottles -1
    stanza = str(bottles) + " bottles of milk on the wall,\n" + str(bottles) +  " bottles of milk,\n" "Take one down, pass it around,\n" + str(bottles) + " bottles of milk on the wall,\n"
    print(stanza)

print("no more bottles of milk on the wall")

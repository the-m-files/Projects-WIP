import random
sentence = str(input("type the sentence you want to see become scrambled: "))
bottles = int(input("tell how many times you want to run this process of scrambling: "))
alphabet = list(tuple("abcdefghijklmnopqrstuvwxyz"))
choices = list(tuple(sentence))
alphabet.append(' ')

while bottles > 1:
    scramble = str.maketrans(random.choice(choices), random.choice(alphabet))
    bottles -= 1
    sentence = (sentence.translate(scramble))
    print(sentence)
#P.S:
#send your essays to your ELA teacher/anywhere they ask for important essays through this code peice. Recommended.

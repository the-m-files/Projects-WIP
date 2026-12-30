
def common_factors(a, b):
  """This is a function that takes two inputs and then returns a set with matching factors."""
    afactors = list()
    bfactors = list()
    for num in range(1, a):
        if a%num == 0:
            afactors.append(num)
    for num in range(1, b):
        if b%num == 0:
            bfactors.append(num)

    bfactors = set(bfactors)
    afactors = set(afactors)
    return (bfactors.intersection(afactors))

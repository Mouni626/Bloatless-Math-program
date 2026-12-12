def exponentiation(base, power):
    ahh = base ** power
    return ahh
def tetration(basest, height):
    if height == 0:
        return 1
    result = 1
    for i in range(height):
        result = basest ** result
    return result
def pentation(basestiest, heightest):
    if heightest == 0:
        return 1
    result = 1
    for i in range(heightest):
        result = tetration(basestiest, result)
    return result
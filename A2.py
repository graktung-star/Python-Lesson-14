def cube_one(n):
    return n**3

def check(n):
    if n % 3 == 0:
        return cube_one(n)
    else:
        return False

print(check(7))
print(check(23010012462321))
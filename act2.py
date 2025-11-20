def cube (n):
    return n**3
def divisible(n):
    if n%3==0:
        return cube(n)
    else:
        return False
print(divisible(3))
print(divisible(4))
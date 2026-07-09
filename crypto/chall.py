from random import *
import sys
sys.setrecursionlimit(1000000000)

def lambc(n):
    return lambda f: lambda x: f(lambc(n-1)(f)(x)) if n > 0 else x

def lambd(c):
    return c(lambda x: x + 1)(0)

def encrypt(a, b):
    ca = lambc(a)
    cb = lambc(b)
    result = lambda f: lambda x: ca(lambda y: cb(f)(y))(x)
    return lambd(result)

flag = b'REDACTED'
key = getrandbits(16)
encrypted = [encrypt(b, key) for b in flag]
print(encrypted)

# [2135372, 2107275, 2332051, 3455931, 3343543, 1461044, 3203058, 3062573, 1376753, 3090670, 1601529, 2669215, 3287349, 3146864, 2669215, 2893991, 2893991, 3343543, 3146864, 927201, 3512125]
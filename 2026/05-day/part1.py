#parti1


file = open("inputExemple.txt","r")
file = open("input.txt","r")
data = file.read()

datalist = data.split(" ")

but = []

for d in datalist:
    but.append(d)

from itertools import *

comb = product(but, repeat=3)
comb = list(comb)
print(list(comb))


def cl(v,n):
    if n == 0:
        return int(v)
    
    else:
        return int(str(v)+str(n))

def mul(v,n):
    return v*int(n)

def div(v,n):
    if v ==0 :
        return 0

    return int(v/int(n))

def rep(v,s,d):

    strv = str(v)
    newv = ""
    for pv in strv:
        if pv == s:
            newv += d
        else:
            newv += pv
    return int(newv)

def octal(v):

    r = str(oct(v))
    return int(r[2:])

def dil(v):
        
    r = str(v)[:-1]
    if len(r) == 0:
        return 0
    return int(r)

def exec(prog):
    val = 0
    for p in prog:
        if len(p) == 3:
            val = cl(val,p[1])
        elif p[1] == "*":
            val = mul(val,p[2])
        elif p[1] == "/":
            val = div(val,p[2])
        elif p[2] == '-':
            val = rep(val,p[1],p[4])
        elif p[1] == "o":
            val = octal(val)
        elif p[1] == "b":
            val = dil(val)
        else:
            print("error")

    
    return val


            

resset = set()
for c in comb:
    result = exec(c)
    if result not in resset:
        print(c,":",result)
    resset.add(result)

print(resset)
print(sum(resset))


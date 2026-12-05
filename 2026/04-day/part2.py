#parti2

file = open("inputExemple.txt","r")
file = open("input.txt","r")
data = file.read()

datalist = data.split("\n")
import itertools

dd = ""
for d in datalist:
    for el in d:
        dd += el

datalist = [dd]

def test2(prog,l,tag):

    i = 0
    while i < l:
        p = prog[i%len(prog)]

        if p != tag[i] and tag[i] != "?":
            return [False,i,i%len(prog)]
        
        i+=1

    return [True,None,None]

def test3(prog,l,tag):

    i = 0
    while i < l:
        p = prog[i%len(prog)]

        if p != tag[i] and tag[i] != "?" and p != "?":
            return [False,i,i%len(prog)]
        
        i+=1

    return [True,None,None]



cpt = 0

d= datalist[0]

prog = []
for x in d:
    if x not in prog and x != "?":
        prog.append(x)

items = set(prog)

tprog = ["r"]
tprog = [c for c in '????g']

while True:
    okok = False
    while okok == False:
        [okok,ind,pos] =test3(tprog,len(d),d)

        if okok:
            break

        tprog.append("?")

    [ok,ind,pos] =test2(tprog,len(d),d)

    if ok:
        break

    if tprog[pos] == "?":
        tprog[pos] = d[ind]
    else:
        print("error")

    
    
print(tprog)
print(len(tprog))
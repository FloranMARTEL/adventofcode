#parti1

file = open("inputExemple.txt","r")
#file = open("input.txt","r")
data = file.read()

datalist = data.split("\n")
import itertools

dd = ""
for d in datalist:
    for el in d:
        dd += el

datalist = [dd]

def test(prog,l,tag):

    i = 0
    while i < l:
        p = prog[i%len(prog)]

        if p != tag[i] and tag[i] != "?":
            return False
        
        i+=1

    return True

cpt = 0

d= datalist[0]

for d in datalist:

    prog = []
    for x in d:
        if x not in prog and x != "?":
            prog.append(x)

    if len(prog) == 0:
        prog =["a"]
     
    res = test(prog,len(d),d)
    if res == True:
        print(len(prog))
        cpt += len(prog)
        continue

    items = set(prog)
    ii = len(items)
    break
    while cpt == 0:
        all_tuples = [
            tup
            for tup in itertools.product(prog, repeat=ii)
        ]

        for t in all_tuples:
            prog = ""
            for el in t:
                prog += el

            res = test(prog,len(d),d)
            if res:
                print(prog)
                print(len(prog))
                cpt += len(prog)
                break
        ii+=1
    
print(cpt)
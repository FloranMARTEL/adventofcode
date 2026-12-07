#parti2

file = open("inputExemple.txt","r")
#file = open("input.txt","r")
data = file.read()

datalist = data.split("\n")


pos = dict()
alldep = dict()
ii = dict()


todel = False

total = len(datalist)
for index in range(total-1,-1,-1):
    d = datalist[index]    

    inst = d.split(" ")

    if inst[2] == "at":
        co = inst[3].split(",")
        pos[inst[0]] = (int(co[0]),int(co[1]))

    elif inst[2] == "between":
        
        dep1 = inst[3]
        dep2 = inst[5]
        depi = inst[0]

        tmp = alldep.get(dep1,[])
        tmp.append([(depi,dep2),lambda x,y: (x[0]+(y[0]-x[0]),x[1]+(y[1]-x[1]))])
        alldep[dep1] = tmp

        tmp = alldep.get(dep2,[])
        tmp.append([(depi,dep1),lambda x,y: (x[0]+(y[0]-x[0]),x[1]+(y[1]-x[1]))])
        alldep[dep2] = tmp

        tmp = alldep.get(depi,[])
        tmp.append([(dep2,dep1),lambda x,y: ((x[0]+y[0])/2,(x[1]+y[1])/2)])
        alldep[depi] = tmp



    elif inst[1] == "is" :

        dep = inst[4]
        depi = inst[0]

        tr = inst[2].split(",")
        tr = (int(tr[0]),int(tr[1]))

        tmp = alldep.get(dep,[])
        tmp.append([(depi),lambda x : (x[0]-tr[0],x[1]-tr[1])])
        alldep[dep] = tmp
        tmp = alldep.get(depi,[])
        tmp.append([(dep),lambda x : (x[0]+tr[0],x[1]+tr[1])])
        alldep[depi] = tmp



def solvbet(el,de,inst):

    for d in list(de):
        if d not in pos:
            r= rec(d)

    if r == None:
        return None
    
    return inst(de[0],de[1])
    


def solvfrom(el,de,inst):

    if d[0] not in pos:
        r = rec(d)

    if r == None:
        return None

    return inst(de[0])    

def rec(el):

    if el in pos:
        return pos[el]

    if el not in alldep:
        return None

    deps = alldep[el]

    for d in deps:
        if len(d[0]) == 2:
            r = solvbet(el,d[0],d[1])
            if r != None:
                pos[el] = r
                break
        elif len(d[0]) == 1:
            r = solvfrom(el,d[0],d[1])
            if r != None:
                pos[el] = r
                break
    if r == None:
        return None
    return pos[el]



print(rec("SHOVEL"))

print(pos["X"])
print(pos.get("X",None))



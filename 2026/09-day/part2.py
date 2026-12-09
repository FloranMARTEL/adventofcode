#parti2

file = open("inputExemple.txt","r")
#file = open("input.txt","r")
data = file.read()

datalist = data.split("\n")


mat = []


Dir4 = [
    (1,0),
    (0,-1),
    (-1,0),
    (0,1)
]

acc = [
    ["|","L","J"],
    ["-","F","L"],
    ["|","F","7"],
    ["-","7","J"]
]

coup = {
    "|" : 2,
    "-" : 3,
    "F" : 5,
    "7" : 7,
    "L" : 11,
    "J" : 13 
}

equi = {
    "|" : {0,2},
    "-" : {1,3},
    "F" : {0,3},
    "7" : {1,0},
    "L" : {2,3},
    "J" : {1,2} 
}

for i,d in enumerate(datalist):
    mat.append([])
    for j,dd in enumerate(d):
        mat[i].append(dd)

def comp():
    di = dict()
    for i in range(len(mat)):
        for j in range(len(mat[i])):
            v = mat[i][j]
            if v == ".":

                for ii,d in enumerate(Dir4):
                    pos = (i+d[0],j+d[1])

                    if pos[0] < 0 or pos[0] >= len(mat):
                        continue

                    if pos[1] < 0 or pos[1] >= len(mat[0]):
                        continue

                    vp = mat[pos[0]][pos[1]]
                    if vp == "." :
                        m = di.get((i,j),dict())
                        m[ii] = True
                        di[(i,j)] = m

                    elif vp in acc[ii]:
                        m = di.get((i,j),dict())
                        m[ii] = False
                        di[(i,j)] = m

                    m = di.get((i,j),dict())
                    ttt = {f:m[f] for f in m if m[f] == False}
                    if len(ttt) == 2:
                        di[(i,j)] = ttt


    return di

cha = True
while cha == True:
    cha = False
    posi = comp()

    cand = {x:posi[x] for x in posi if len(posi[x]) == 2}

    if len(cand) >0:
        cha = True

    for c in cand:
        dirr = cand[c]
        ca = None
        if 0 in dirr and 1 in dirr:
            ca = "7"
        if 1 in dirr and 2 in dirr:
            ca = "J"
        if 2 in dirr and 3 in dirr:
            ca = "L"
        if 3 in dirr and 0 in dirr:
            ca = "F"
        if 0 in dirr and 2 in dirr:
            ca = "|"
        if 1 in dirr and 3 in dirr:
            ca = "-"
        
        if ca == None:
            print("error")

        mat[c[0]][c[1]] = ca


di = dict()
for i in range(len(mat)):
    for j in range(len(mat[i])):
        v = mat[i][j]
        if v == ".":

            for ii,d in enumerate(Dir4):
                pos = (i+d[0],j+d[1])

                if pos[0] < 0 or pos[0] >= len(mat):
                    continue

                if pos[1] < 0 or pos[1] >= len(mat[0]):
                    continue

                vp = mat[pos[0]][pos[1]]

                if vp != "#":
                    m = di.get((i,j),set())
                    m.add((pos[0],pos[1]))
                    di[(i,j)] = m

        elif v == "#":
            pass
        elif v in equi:
            ldi = equi[v]
            for l in ldi:
                m = di.get((i,j),set())
                pos = (Dir4[l][0]+i,Dir4[l][1]+j)
                m.add((pos[0],pos[1]))
                di[(i,j)] = m



def trouver_cycle_hamiltonien(graphe: dict[int, list[int]]) -> list[int] | None:
    sommets = list(graphe.keys())
    n = len(sommets)
    if n == 0:
        return None

    depart = sommets[0]
    chemin = [depart]
    current = chemin[-1]
    voisin = list(graphe[current])
    if len(voisin) == 2:
        chemin = [voisin[0],depart,voisin[1]]

    visites = {el for el in chemin}


    def rec(chemin,visites):
        
        while True:


            current = chemin[-1]

            visites.add(current)
            vt = graphe[current]

            if len(chemin) == n:
                if chemin[0] in vt:
                    return chemin
                else:
                    return False

            voisin = list(vt.difference(visites))
            if len(voisin) == 1:
                chemin.append(voisin[0])
                visites.add(voisin[0])
            elif len(voisin) ==0:
                return False
            else:
                for v in voisin:
                    newpath = chemin+[v]
                    res = rec(newpath[:],set(list(visites)))
                    if res != False:
                        return res

                if res == False:
                    break

        if res == False:
            return False

    return rec(chemin,visites)


res = trouver_cycle_hamiltonien(di)

for i in range(len(res)):
    v = res[i]
    if mat[v[0],v[1]] == ".":
        prev = res[i-1]
        nexte = res[i+1]
        dirr = (prev,nexte)
        if 0 in dirr and 1 in dirr:
            ca = "7"
        if 1 in dirr and 2 in dirr:
            ca = "J"
        if 2 in dirr and 3 in dirr:
            ca = "L"
        if 3 in dirr and 0 in dirr:
            ca = "F"
        if 0 in dirr and 2 in dirr:
            ca = "|"
        if 1 in dirr and 3 in dirr:
            ca = "-"
        
        if ca == None:
            print("error")

        mat[c[0]][c[1]] = ca



s = 0
for i in range(len(mat)):
    for j in range(len(mat[i])):
        if mat[i][j] in (".","#"):
            continue

        s += coup[mat[i][j]] * (1+i+1000*j)


print(s)
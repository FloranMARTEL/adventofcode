#parti2
from Gif import GifMaker

size = (100,150)
postext = (10,10)
gif = GifMaker('Source_Code_Pro\\PressStart2P-Regular.ttf',8,size)

file = open("inputExemple.txt","r")
# file = open("input.txt","r")
data = file.read()

datalist = data.split("\n")
from copy import deepcopy


def mattostr(mat):
    text = ""
    for i in range(len(mat)):
        for j in range(len(mat[i])):
            text += str(mat[i][j]).replace("."," ")
        text+="\n"
    
    return text

def currentmat(mat,path):
    newmat = deepcopy(mat)

    # for i in range(len(newmat)):
    #     for j in range(len(newmat[i])):
    #         if newmat[i][j] != "#":
    #             newmat[i][j] = " "

    for i in range(1,len(path)-1):
        v = path[i]
        if newmat[v[0]][v[1]] != "#":
            ca = None
            prev = path[i-1]
            nexte = path[(i+1)%len(path)]
            prev = toDir4[(prev[0]-v[0],prev[1]-v[1])]
            nexte = toDir4[(nexte[0]-v[0],nexte[1]-v[1])]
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
                ca = "."

            newmat[v[0]][v[1]] = ca
    # newmat[path[0][0]][path[0][1]] = "?"
    # newmat[path[-1][0]][path[-1][1]] = "?"
    return newmat

def isconnec(graph,setgraph,visited):

    lookat = setgraph.difference(visited)

    que = [next(iter(lookat))]
    allset = set()
    while len(que) > 0:
        q = que.pop()
        allset.add(q)
        v = graph[q]
        v = v.difference(visited)
        for vi in v:
            if vi not in allset:
                que.append(vi)
    
    return len(allset) == len(lookat)



        

mat = []

Dir4 = [
    (1,0),
    (0,-1),
    (-1,0),
    (0,1)
]

toDir4 = {
    (1,0) : 0,
    (0,-1) : 1,
    (-1,0) : 2,
    (0,1) : 3
}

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

gif.crate_image()
gif.writeText(postext,mattostr(currentmat(mat,[])))
gif.checkImage()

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
    
    gif.crate_image()
    gif.writeText(postext,mattostr(currentmat(mat,[])),color=(0, 69,255))
    gif.checkImage(200)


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


fli = 0

gif.crate_image()
gif.writeText(postext,mattostr(currentmat(mat,[])))
gif.checkImage()


def trouver_cycle_hamiltonien(graphe: dict[int, list[int]]) -> list[int] | None:
    sommets = list(graphe.keys())
    setgraph = set(graphe.keys())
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
        global fli
        fli += 1
        # aa = currentmat(mat,chemin)


        if isconnec(graphe,setgraph,visites) == False:
            return False
        
        while True:
            # aa = currentmat(mat,chemin)
            
            if fli%1 == 0:
                gif.crate_image()
                gif.writeText(postext,mattostr(currentmat(mat,chemin)),color=(255,0,0))
                gif.checkImage(50)
                print("gif")

            current = chemin[-1]

            visites.add(current)
            vt = graphe[current]

            if len(chemin) == n:
                if chemin[0] in vt:
                    return chemin
                else:
                    print("fini")
                    return False

            voisin = list(vt.difference(visites))

            if len(voisin) == 1:
                vt2 = graphe[voisin[0]]
                dernier = chemin[-1]
                premier = chemin[0]
                voisin2 = [v for v in vt2 if v not in visites or v in (dernier,premier)]
                # voisin2 = list(vt2.difference(set(chemin[:-1])))
                
                if current not in voisin2:
                    return False

                if voisin[0] in visites:
                    return False
                chemin.append(voisin[0])
                visites.add(voisin[0])
            elif len(voisin) ==0:
                return False
            else:
                # current2 = chemin[-2]
                # mydir = (current[0]-current2[0],current[1]-current2[1])
                # prio = (current[0]+mydir[0],current[1]+mydir[1])
                # if prio in voisin:
                #     voisin.remove(prio)
                #     voisin.insert(0,prio)

                allvois = []
                found = False
                for v in voisin:
                    vt2 = graphe[v]
                    dernier = chemin[-1]
                    premier = chemin[0]
                    voisin2 = [v for v in vt2 if v not in visites or v in (dernier,premier)]
                    allvois.append(voisin2)
                    if len(voisin2) == 2 and current in voisin2:
                        chemin.append(v)
                        visites.add(v)
                        found = True
                        break
                
                if found:
                    continue

                # //
                res = False
                for iii,v in enumerate(voisin):
                    voisin2 = allvois[iii]
                    # voisin2 = list(vt2.difference(set(chemin[:-1])))
                    
                    if current in voisin2:
                        if v not in visites:
                            newpath = chemin+[v]
                            res = rec(newpath,visites.copy())
                            if res != False:
                                return res

                if res == False:
                    break

        if res == False:
            return False

    return rec(chemin,visites)


res = trouver_cycle_hamiltonien(di)

    

newmat = deepcopy(mat) 

for i in range(len(res)):
    v = res[i]
    if newmat[v[0]][v[1]] != "#":
        ca = None
        prev = res[i-1]
        nexte = res[(i+1)%len(res)]
        prev = toDir4[(prev[0]-v[0],prev[1]-v[1])]
        nexte = toDir4[(nexte[0]-v[0],nexte[1]-v[1])]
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
            ca = "."

        newmat[v[0]][v[1]] = ca


gif.crate_image()
gif.writeText(postext,mattostr(currentmat(mat,res+[res[0]])),color=(0,255,0))
gif.checkImage(1000)

s = 0
for i in range(len(newmat)):
    for j in range(len(newmat[i])):
        if newmat[i][j] in (".","#"):
            continue

        s += coup[newmat[i][j]] * (1+i+1000*j)

gif.creatGIF("figp2v2")
print(s)
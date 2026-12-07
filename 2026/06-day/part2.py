#parti2
file = open("inputExemple.txt","r")
file = open("input.txt","r")
data = file.read()

datalist = data.split("\n")


graph = dict()
for d in datalist:
    
    l = d.split("-")
    a = l[0]

    bb = l[1]
    for b in bb.split(","):
        cur = graph.get(b,set())
        cur.add(a)
        graph[b] = cur

        cur2 = graph.get(a,set())
        cur2.add(b)
        graph[a] = cur2



corn = None

for g in graph:
    if len(graph[g]) == 2:
        corn = g
        break


def addmat(cord,val):

    while cord[0] >= len(mat):
        mat.append([])
    
    while cord[1] >= len(mat[cord[0]]):
        mat[cord[0]].append(None)

    mat[cord[0]][cord[1]] = val
    pos[val] = (cord[0],cord[1])
    seen.add(val)


mat = [[corn]]
pos = {corn:(0,0)}
seen = {corn}

l=0
c=0

while True:

    el = mat[l][c]
    cord = pos[el]
    cand = list(graph[el].difference(seen))

    if len(cand) == 1:
        cand = (cand[0],mat[l+1][c])

    
    elif len(cand) == 0:
        l+=1
        c=0
        cand = list(graph[mat[l][c]].difference(seen))
        if len(cand) == 0:
            break
        addmat((l+1,c),cand[0])
        break
        
    elif len(cand) > 2:
        print("erreur")
        

    addmat((cord[0],cord[1]+1),cand[0])
    addmat((cord[0]+1,cord[1]),cand[1])

    inter = graph[cand[0]].intersection(graph[cand[1]]).difference(seen)
    if len(inter) == 0:
        break

    inter = list(inter)[0]
    addmat((cord[0]+1,cord[1]+1),inter)

    c += 1

while True:
    if l+1 >= len(mat):
        break
    if c+1 >= len(mat[l]):
        l+=1
        c=0
        cand = list(graph[mat[l][c]].difference(seen))
        if len(cand) == 0:
            break
        addmat((l+1,c),cand[0])
        

        continue

    cand = (mat[l][c+1],mat[l+1][c])

    inter = graph[cand[0]].intersection(graph[cand[1]]).difference(seen)
    if len(inter) == 0:
        break

    inter = list(inter)[0]
    addmat((l+1,c+1),inter)

    c += 1


print("mat")

print(mat[len(mat)//2][len(mat[0])//2])

from copy import deepcopy


def rotate(matrix: list[list[int]]) -> None:
    n = len(matrix)
    for i in range(n):
        for j in range(i, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
    for row in matrix:
        row.reverse()
    
    return matrix

def mirror(matrix: list[list[int]]) -> None:
    matrix.reverse()
    return matrix

def inmat(mat,l,c):
    if l<0 or l >= len(mat):
        return False
    if c<0 or c >= len(mat[l]):
        return False
    return True

def check(mat,pos):

    cord1 = pos["1"]
    difl = cord1[0]-47
    difc = cord1[1]-30

    # difl = cord1[0]-11
    # difc = cord1[1]-20
    
    co1 = (29+difl,59+difc)
    co2 = (56+difl,35+difc)

    # co0 = (11+difl,20+difc)
    # co1 = (10+difl,22+difc)
    # co2 = (12+difl,20+difc)
    if inmat(mat,co1[0],co1[1]) == False or inmat(mat,co2[0],co2[1]) == False:
        return False

    if mat[co1[0]][co1[1]] != "2":
        return False
    if mat[co2[0]][co2[1]] != "3":
        return False
    
    print(pos["2026"][0]-difl,pos["2026"][1]-difc)
    return True

def newpos(mat):
    d = dict()
    for i in range(len(mat)):
        for j in range(len(mat[i])):
            d[mat[i][j]] = (i,j)
    
    return d

for i in range(4):
    mat = rotate_clockwise(mat)
    pos = newpos(mat)
    ok = check(mat,pos)
    print(pos["2026"])
    print(ok)

mat = mirror_vertical(mat)



for i in range(4):
    mat = rotate_clockwise(mat)
    pos = newpos(mat)
    ok = check(mat,pos)
    print(ok)


    


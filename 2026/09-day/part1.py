#parti1

file = open("inputExemple.txt","r")
# file = open("input.txt","r")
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


# for i in range(len(mat)):
#     for j in range(len(mat[i])-2):
#         v1 = mat[i][j]
#         v2 = mat[i][j+2]
#         cou = (v1,v2)
#         if v1 in ("F","L") and v2 in ("J","7"):
#              mat[i][j+1] = "-"


# for j in range(len(mat[0])):
#     for i in range(len(mat)-2):
#         v1 = mat[i][j]
#         v2 = mat[i+2][j]
#         cou = (v1,v2)
#         if v1 in ("F","7") and v2 in ("J","L"):
#              mat[i+1][j] = "|"


s = 0
for i in range(len(mat)):
    for j in range(len(mat[i])):
        if mat[i][j] in (".","#"):
            continue

        s += coup[mat[i][j]] * (1+i+1000*j)


res = None
print(s)

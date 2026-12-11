#parti2


file = open("inputExemple.txt","r")
file = open("input.txt","r")
data = file.read()

datalist = data.split("\n\n")

Dir4 = [
    (1,0),
    (0,-1),
    (-1,0),
    (0,1)
]


cDir4 = {
    "D" : (1,0),
    "L" : (0,-1),
    "U" : (-1,0),
    "R" : (0,1)
}
d = datalist[1]

statrs = []
ends = []
prog = "RRDDRRDDDDLLULLDDRDDRUURRUURRDDDD"

prog = "RRDDRRUURRDLLDLLDDRDRRRDDR"


# prog = "DDRDDRUUUURRDDLLDDRRUUUURRRRDDDD"
# prog = "DDRDDRUUUURRDRRDDLLDDRRUUUURRRRDDDD"
# prog = "DDRDDRUUUURRDDLLUURRRRDDDDRRDDRR"
ma = d.split("\n")
ma2 = []
for i in range(len(ma)):
    ma2.append([])
    for j in range(len(ma[i])):
        v = ma[i][j]
        ma2[i].append(v)
        if v == "@":
            statrs.append((i,j))
        if v == "S":
            ends.append((i,j))
        

for l in prog:
    
    di = cDir4[l]
    indipos = tuple(statrs.copy())

    
    nindipos = [(p[0]+di[0],p[1]+di[1]) for p in indipos]

    for i in range(len(nindipos)):
        if ma2[nindipos[i][0]][nindipos[i][1]] == "#":
            nindipos[i] = indipos[i]

    statrs = nindipos
    for p in indipos:
        ma2[p[0]][p[1]] = "."
    
    for p in statrs:
        ma2[p[0]][p[1]] = "@"

    text = ""
    for i in range(len(ma2)):
        text += "\n"
        for j in range(len(ma2[0])):
            text += ma2[i][j]

    print(text)

    
print((len(prog)))
print(38173500 * len(prog))
print(38173500 * 26)
print("ici")




    
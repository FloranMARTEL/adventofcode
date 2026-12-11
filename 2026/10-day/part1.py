#parti1

file = open("inputExemple.txt","r")
file = open("input.txt","r")
data = file.read()

datalist = data.split("\n\n")

def dij(graph,start,ends):

        view = {start}
        tab = {start : 0}
        parent = {start : None}

        cc = start
        sew = set()

        candidat = None

        while candidat == None or len(candidat) != 0:

            candidat = []

            des = graph[cc]
            for key in des:
                if des[key] not in sew:
                    candidat.append((cc,key,des[key]))

            for c in candidat:
                if c[1] not in tab:
                    tab[c[1]] = tab[c[0]]+c[2]
                    parent[c[1]] = c[0]
                
                elif tab[c[1]] > tab[c[0]]+c[2]:
                    tab[c[1]] = tab[c[0]]+c[2]
                    parent[c[1]] = c[0]

                #del graph[c[0]][c[1]]

                view.add(c[1])

            min = None
            e = None
            for elem  in view.difference(sew):
                if min == None or min > tab[elem]:
                    min = tab[elem]
                    e = elem

            
            if e != None:
                sew.add(e)
                cc = e
            else:
                print("erreur")
                break
            
        for end in ends:
            path = [end]
            curent = end
            if curent not in parent:
                continue
            while curent != start:
                curent = parent[curent]
                path.append(curent)
            path =  list(reversed(path))
            return path

Dir4 = [
    (1,0),
    (0,-1),
    (-1,0),
    (0,1)
]

res = 1
for d in datalist:
    su = 0
    graph = dict()

    statrs = []
    ends = []

    ma = d.split("\n")
    for i in range(len(ma)):
        for j in range(len(ma[i])):
            v = ma[i][j]
            if v != "#":
                
                vois = graph.get((i,j),dict())
                for di in Dir4:
                    pos = (i+di[0],j+di[1])

                    if pos[0] < 0 or pos[0] > len(ma):
                        continue

                    if pos[1] < 0 or pos[1] > len(ma[0]):
                        continue
                    
                    if ma[pos[0]][pos[1]] == "#":
                        continue

                    vois[pos] = 1
                
                graph[(i,j)] = vois
            
            if v == "@":
                statrs.append((i,j))
            if v == "S":
                ends.append((i,j))

    for s in statrs:
        rep = dij(graph,s,ends)
        su += len(rep)-1
        print("su: ",su)

    res *= su

print("res: ",res)




                        

    
#parti2


file = open("inputExemple.txt","r")
file = open("input.txt","r")
data = file.read()

datalist = data.split("\n\n")
# del datalist[1]

def h(v,goal):

    dif = []
    for i in range(len(v)):
        dif.append(abs(goal[i][0] - v[i][0]) + abs(goal[i][1] - v[i][1]) )
        
    return max(dif)

def gen_node(curent):

    indipos = curent

    vois = []
    for di in Dir4:
        nindipos = [(p[0]+di[0],p[1]+di[1]) for p in indipos]

        for i in range(len(nindipos)):
            if ma[nindipos[i][0]][nindipos[i][1]] == "#":
                nindipos[i] = indipos[i]

        newexplo = tuple(nindipos)
        
        vois.append(newexplo)
    
    return vois

import heapq

def myas(start,end):

    parent = {start : None}
    coup = {start : 0}

    openlist = [start]

    openheap = []
    heapq.heappush(openheap, (0, 0, start))
    closed = set()
    cpt = 0
    while openheap:
        cpt+=1
        # print(cpt,len(parent))
        f, current_g, current = heapq.heappop(openheap)

        if current in closed:
            continue
        closed.add(current)

        if current == end:
            # Reconstituer le chemin
            path = [current]
            while current in parent:
                current = parent[current]
                path.append(current)
            return path[::-1]


        neighbor = gen_node(current)


        for n in neighbor:

            cost = current_g + 1

            if n not in coup or cost < coup[n]:
                coup[n] = cost
                parent[n] = current
                f_cost = cost + h(n,end)
                heapq.heappush(openheap, (f_cost, cost, n))

    
    return []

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
            
            if v == "@":
                statrs.append((i,j))
            if v == "S":
                ends.append((i,j))
        

    print("start")
    rep = myas(tuple(statrs),tuple(ends))
    su += len(rep)-2
    print("su: ",su)

    res *= su

print("res: ",res)

    
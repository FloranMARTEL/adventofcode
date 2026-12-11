#parti2

from Gif import GifMaker

file = open("inputExemple.txt","r")
file = open("input.txt","r")
data = file.read()

datalist = data.split("\n\n")
# del datalist[1]
size = (820,650)
postext = (20,10)
gif = GifMaker('Source_Code_Pro\\PressStart2P-Regular.ttf',8,size)

# del datalist[0]
# del datalist[0]
# del datalist[0]
# del datalist[0]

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




def tabtotext(tab):
    text = ""
    for i in range(len(tab)):
        text += "\n"
        for j in range(len(tab[0])):
            text += tab[i][j]
    
    return text

from copy import deepcopy  

res = 1
for index,d in enumerate(datalist):

    # ///
    ma = d.split("\n")
    ma2 = []
    ma2vide = []
    ma2S = []
    for i in range(len(ma)):
        ma2.append([])
        ma2vide.append([])
        ma2S.append([])
        for j in range(len(ma[i])):
            v = ma[i][j]
            if v in ("@","S","."):
                ma2[i].append(" ")
            else:
                ma2[i].append(v)

            ma2vide[i].append(" ")

            if v in ("S"):
                ma2S[i].append("S")
            else:
                ma2S[i].append(" ")
    # /////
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

    rep = rep[1:]
    # ///
    for i,l in enumerate(rep):
        mcop = deepcopy(ma2vide)

        for p in l:
            mcop[p[0]][p[1]] = "@"
        


        tmap = tabtotext(ma2)
        trob = tabtotext(mcop)
        tS = tabtotext(ma2S)
        newpos = (postext[0],postext[1])#+index*100

        gif.crate_image()
        gif.writeText((10,10),"LAB : " +str(index),color=(0,255,80))
        gif.writeText(newpos,tmap)
        gif.writeText(newpos,tS,color=(0,255,0))
        gif.writeText(newpos,trob,color=(255,0,0))
        gif.checkImage()


        



    res *= su

gif.creatGIF("gif2")

print("res: ",res)

    
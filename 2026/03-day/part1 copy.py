#parti2

file = open("inputExemple.txt","r")
file = open("input.txt","r")
data = file.read()

datalist = data.split("\n")

ma = []
for i,d in enumerate(datalist):
    ma.append([])
    for c in d:
        ma[i].append(c)

cpt =0
square = set()
s2 = []
for i1 in range(len(ma)):
    for j1 in range(len(ma[i1])):
        p1 = ma[i1][j1]
        if p1 == "#":
            print("sta")
            for i2 in range(i1,len(ma)):
                for j2 in range(j1+1,len(ma[i2])):
                    p2 = ma[i2][j2]
                    if p2 == "#":

                        difi = i2-i1
                        difj = j2-j1

                        ii1 = i1+difj
                        jj1 = j1-difi
                        
                        ii2 = i2+difj
                        jj2 = j2-difi


                        if ii1 >= len(ma) or ii2 >= len(ma) or jj1 >= len(ma[i1]) or jj2 >= len(ma[i1]) :
                            continue

                        if jj1 < 0 or jj2 < 0:
                            continue

                        p3 = ma[ii1][jj1]
                        p4 = ma[ii2][jj2]

                        if p3 == p4 and p4 == "#":
                            square.add(((i1,j1),(i2,j2),(ii1,jj1),(ii2,jj2)))
                            s= set()
                            s.add((i1,j1))
                            s.add((i2,j2))
                            s.add((ii1,jj1))
                            s.add((ii2,jj2))
                            f = True
                            for a in s2:
                                if s == a:
                                    f= False
                            if f:
                                s2.append(s)
                            cpt+=1
                    

print(cpt)
print(len(square))
print(len(s2))

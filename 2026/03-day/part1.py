#parti1

file = open("inputExemple.txt","r")
file = open("input.txt","r")
data = file.read()

datalist = data.split("\n")

ma = []
for i,d in enumerate(datalist):
    ma.append([])
    for c in d:
        ma[i].append(c)

square = set()
cpt =0
for i in range(len(ma)):
    for j in range(len(ma[i])):

        p1 = ma[i][j]
        if p1 == "#":
            print("sta")
            for jj in range(j+1,len(ma[i])):
                p2 = ma[i][jj]
                if p2 == "#":

                    ii = i + (jj-j)
                    if ii >= len(ma):
                        continue

                    p3 = ma[ii][j]
                    p4 = ma[ii][jj]

                    if p3 == p4 and p4 == "#":
                        square.add((p1,p2,p3,p4))
                        cpt+=1

print(len(square))
print(cpt)

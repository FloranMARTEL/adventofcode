#parti2

file = open("inputExemple.txt","r")
file = open("input.txt","r")
data = file.read()

datalist = data.split("\n")
import numpy as np

def ineed(s,l):

    c = ((s+l)-len(rubii))*-2
    myi = int(np.roots([1, 1, c])[1])

    return myi

rub = datalist[0].split(" ")[1]
rubii = datalist[0].split(" ")[1]
start = int(datalist[1].split(" ")[2]) + 100000000000000
lenth = int(datalist[2].split(" ")[2]) 

maxi = ineed(start,lenth)+1
i = 0
while len(rub) <= maxi*2+1:

    if i%100 == 0:
        print(len(rub))

    part = rub[i:i+i+1]

    rub = rub + part[::-1]

    if len(rub) >= start + lenth:
        break

    i+=1


maxs = ineed(start,0)
startrub = int(len(rubii)+(((maxs-1)*((maxs-1)+1))/2))
newrub = ""
for i in range(maxs-1,maxi):
    newrub += rub[i:i+i+1][::-1]

res = newrub[start-1-startrub:start-1-startrub+lenth]

print(res)
print(len(res))

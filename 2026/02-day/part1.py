#parti1

file = open("inputExemple.txt","r")
file = open("input.txt","r")
data = file.read()

datalist = data



loop = "roygbv"

i=0
di = 0
ind_r = None

aaa = loop
loop = "r"+datalist
datalist = aaa


ind = 0
while True:
    d = datalist[ind%len(datalist)]


    if d == loop[i]:

        if ind_r == None:
            ind_r = ind
        else:
            di += ind-ind_r
            ind_r = ind
        
        i = i+1

        if i >= len(loop):
            break

    ind+=1



print(di)
#parti2


file = open("inputExemple.txt","r")
file = open("input.txt","r")
data = file.read()

datalist = data



loop = "roygbv"

i=0
di = 0
ind_r = None

aaa = loop
loop = datalist
datalist = aaa

setlo = set()

didi = dict()
didi["r"] = None
didi["o"] = None
didi["y"] = None
didi["g"] = None
didi["b"] = None
didi["v"]  = None

def maxarg(c):
    maximum = None
    argument= None
    for i in c:
        if maximum == None or c[i] > maximum:
            maximum = c[i]
            argument = i
    return (argument,maximum) 

def notnono(do):
    
    for c in do:
        if do[c] == None:
            return False
    
    return True

def reset(do):

    for c in do:
        do[c] = None



cpt = {}

for l in loop:
    cpt[l] = cpt.get(l,0) + 1


ind = 0
while True:
    d = datalist[ind%len(datalist)]
    
    if d =="r" and ind_r == None:
        ind_r = ind
        continue

    else:
        i2 = ind+1
        while notnono(didi) == False:
            d2 = datalist[i2%len(datalist)]

            if d2 in didi and didi[d2] == None:
                didi[d2] = i2-ind
            
            i2+=1
        i2-=1
        
        while True:
            (marg,val) = maxarg(didi)

            if len(didi) == 0:
                break

            if cpt.get(marg,0) > 0:
                print(marg)
                cpt[marg] -= 1

                di+= i2-ind
                break
            else:
                
                del didi[marg]

            if val == None:
                break
        
        if val == None:
            break
        reset(didi)
        ind = i2 




print(di)
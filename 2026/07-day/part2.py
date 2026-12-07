#parti2

file = open("inputExemple.txt","r")
file = open("input.txt","r")
data = file.read()

datalist = data.split("\n")


pos = dict()
dep = dict()
def tt(l):
    text = ""
    for dd in l:
        text+=dd
    return text 
    
import numpy as np

todel = False
while "X" not in pos:
    #print(len(datalist))
    total = len(datalist)
    if total == 511:
        f = open("log.txt","a")
        f.write(tt([k+"\n" for k in datalist]))
        n = (max([pos[x][0] for x in pos]),max([pos[x][1] for x in pos]))
        b = (min([pos[x][0] for x in pos]),min([pos[x][1] for x in pos]))
        print(n)
        print(b)
        print((n[0]-b[0],n[1]-b[1]))
        print(0)
        break
    for index in range(total-1,-1,-1):
        d = datalist[index]    

        inst = d.split(" ")

        if inst[2] == "at":
            co = inst[3].split(",")
            pos[inst[0]] = (int(co[0]),int(co[1]))
            todel = True

        elif inst[2] == "between":
            
            dep1 = inst[3]
            dep2 = inst[5]

            if inst[0] in pos and dep1 in pos:
                
                co1 = pos[dep1]
                co = pos[inst[0]]
                dif = (co1[0]-co[0],co1[1]-co[1])

                co2 = (co[0]-dif[0],co[1]-dif[1])
                pos[dep2] = co2
                todel = True

            
            if inst[0] in pos and dep2 in pos:

                co1 = pos[dep2]
                co = pos[inst[0]]
                dif = (co1[0]-co[0],co1[1]-co[1])

                co2 = (co[0]-dif[0],co[1]-dif[1])
                pos[dep1] = co2
                todel = True
            

            if dep1 in pos and dep2 in pos:
                co1 = pos[dep1]
                co2 = pos[dep2]
                new = ((co1[0]+co2[0])/2,(co1[1]+co2[1])/2)
                pos[inst[0]] = new
                todel = True
            
            if dep1 not in pos and dep2 not in pos and inst[0] not in pos:
                pass
                # print("no info")


        elif inst[1] == "is" :

            dep = inst[4]

            if inst[0] in pos:
                co = pos[inst[0]]
                tr = inst[2].split(",")
                mo = (int(tr[0]),int(tr[1]))
                new = (co[0]-mo[0],co[1]-mo[1])
                pos[dep] = new
                todel = True


            if dep in pos:
            
                codep = pos[dep]
                tr = inst[2].split(",")
                co = (int(tr[0]),int(tr[1]))

                pos[inst[0]] = (codep[0]+co[0],codep[1]+co[1])
                todel = True

            if dep not in pos and inst[0] not in pos:
                pass
                # print("no info")

        else :
            print("erreur??")

        if todel:
            del datalist[index]
        
        todel = False


print(pos["X"])
print(pos.get("X",None))



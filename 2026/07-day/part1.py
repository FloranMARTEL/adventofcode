#parti1

file = open("inputExemple.txt","r")
file = open("input.txt","r")
data = file.read()

datalist = data.split("\n")


pos = dict()
dep = dict()


while "SHOVEL" not in pos:
    for index in range(len(datalist)-1,-1,-1):
        d = datalist[index]    

        inst = d.split(" ")

        if inst[2] == "at":
            co = inst[3].split(",")
            pos[inst[0]] = (int(co[0]),int(co[1]))
            del datalist[index]
        elif inst[2] == "between":
            
            dep1 = inst[3]
            dep2 = inst[5]
            if dep1 not in pos or dep2 not in pos:
                continue

            co1 = pos[dep1]
            co2 = pos[dep2]

            pos[inst[0]] = ((co1[0]+co2[0])/2,(co1[1]+co2[1])/2)
            del datalist[index]


        elif inst[1] == "is" :

            dep = inst[4]

            if dep not in pos:
                continue
            
            codep = pos[dep]
            tr = inst[2].split(",")
            co = (int(tr[0]),int(tr[1]))

            pos[inst[0]] = (codep[0]+co[0],codep[1]+co[1])

            del datalist[index]

print(pos["SHOVEL"])


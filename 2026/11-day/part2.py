#parti2
from  functools import *
file = open("inputExemple.txt","r")
file = open("input.txt","r")
data = file.read()

datalist = data.split("\n")

oper = {
    "-" : lambda x,y : x-y,
    "+" : lambda x,y : x+y
}

opersup = {
    "<" : lambda x,y : x >= y,
    ">" : lambda x,y : x <= y
}

swoper = {
    "-" : "+",
    "+" : "-"
}


acc = 2026
all_input = dict()
def rec(i,acc):



    fl = 0

    while True:

        s = all_input.get(i,set())

        if acc in s:
            return fl

        s.add(acc)
        all_input[i]=s

        if i <= -1:
            return fl+1

        d = datalist[i]
        inst = d.split(" ")


        if len(inst) >5  and inst[5] == "if":
            
            op = inst[7]
            opv = int(inst[8])

            cal1 = inst[2]
            op1 = inst[3]
            cal2 = inst[4]

            if cal2 == "acc":
                cal1 = int(cal1)
                cal2 = acc
                cal1,cal2 = -cal2,-cal1 

            if cal1 == "acc":
                cal2 = int(cal2)
                cal1 = acc
                op1 = swoper[op1]

            
            acctemp = oper[op1](cal1,cal2)

            if opersup[op](acc,opv):
                # fl = fl.union(rec(i-1,acc))

                if opersup[op](acctemp,opv) == False:
                    fl = fl+rec(i-1,acctemp)
                
                i-=1

            else:
                acc = acctemp
                i-=1
        else:
            cal1 = inst[2]
            op1 = inst[3]
            cal2 = inst[4]

            if cal2 == "acc":
                cal1 = int(cal1)
                cal2 = acc
                cal1,cal2 = -cal2,-cal1 

            if cal1 == "acc":
                cal2 = int(cal2)
                cal1 = acc
                op1 = swoper[op1]
            
            acc = oper[op1](cal1,cal2)

            i-=1

    return fl




res=rec(len(datalist)-1,2026) 


print("--")
print(res)



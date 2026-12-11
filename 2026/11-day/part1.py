#parti1

file = open("inputExemple.txt","r")
file = open("input.txt","r")
data = file.read()

datalist = data.split("\n")

oper = {
    "-" : lambda x,y : x-y,
    "+" : lambda x,y : x+y
}

swoper = {
    "-" : "+",
    "+" : "-"
}


acc = 2026

for d in datalist:

    inst = d.split(" ")

    cal1 = inst[2]
    op1 = inst[3]
    cal2 = inst[4]

    if len(inst) >5  and inst[5] == "if":

        op = inst[7]

        opv = int(inst[8])

        if op == "<":

            if acc >= opv:
                continue
        
        if op == ">":

            if acc <= opv:
                continue
    

    if cal2 == "acc":
        cal1 = int(cal1)
        cal2 = acc
    if cal1 == "acc":
        cal2 = int(cal2)
        cal1 = acc
    
    acc = oper[op1](cal1,cal2)

    print(acc)

print("--")
print(acc)
    

            

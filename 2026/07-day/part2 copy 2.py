#parti2

file = open("inputExemple.txt","r")
file = open("input.txt","r")
data = file.read()

datalist = data.split("\n")


pos = dict()
alldep = dict()
ii = dict()


todel = False

total = len(datalist)

variables = dict()
equations = []

from sympy import *


for index in range(total-1,-1,-1):
    d = datalist[index]    

    inst = d.split(" ")

    if inst[2] == "at":
        co = inst[3].split(",")
        pos[inst[0]] = (int(co[0]),int(co[1]))
        
        if inst[0] not in variables:
            variables[inst[0]] = (symbols(inst[0]+"x"),symbols(inst[0]+"y"))

        equations.append(Eq(variables[inst[0]][0],pos[inst[0]][0]))
        equations.append(Eq(variables[inst[0]][1],pos[inst[0]][1]))

    elif inst[2] == "between":
        
        dep1 = inst[3]
        dep2 = inst[5]
        depi = inst[0]
        
        if dep1 not in variables:
            variables[dep1] = (symbols(dep1+"x"),symbols(dep1+"y"))
        if dep2 not in variables:
            variables[dep2] = (symbols(dep2+"x"),symbols(dep2+"y"))
        if depi not in variables:
            variables[depi] = (symbols(depi+"x"),symbols(depi+"y"))

        # tmp = alldep.get(dep1,[])
        # tmp.append([(depi,dep2),lambda x,y: (x[0]+(y[0]-x[0]),x[1]+(y[1]-x[1]))])
        # alldep[dep1] = tmp
        # equations.append(Eq(variables[depi][0]+(variables[dep2][0]-variables[depi][0]),variables[dep1][0]))
        # equations.append(Eq(variables[depi][1]+(variables[dep2][1]-variables[depi][1]),variables[dep1][1]))

        # tmp = alldep.get(dep2,[])
        # tmp.append([(depi,dep1),lambda x,y: (x[0]+(y[0]-x[0]),x[1]+(y[1]-x[1]))])
        # alldep[dep2] = tmp
        # equations.append(Eq(variables[depi][0]+(variables[dep1][0]-variables[depi][0]),variables[dep2][0]))
        # equations.append(Eq(variables[depi][1]+(variables[dep1][1]-variables[depi][1]),variables[dep2][1]))

        tmp = alldep.get(depi,[])
        tmp.append([(dep2,dep1),lambda x,y: ((x[0]+y[0])/2,(x[1]+y[1])/2)])
        alldep[depi] = tmp
        equations.append(Eq((variables[dep2][0]+variables[dep1][0])/2,variables[depi][0]))
        equations.append(Eq((variables[dep2][1]+variables[dep1][1])/2,variables[depi][1]))




    elif inst[1] == "is" :

        dep = inst[4]
        depi = inst[0]

        if dep not in variables:
            variables[dep] = (symbols(dep+"x"),symbols(dep+"y"))
        if depi not in variables:
            variables[depi] = (symbols(depi+"x"),symbols(depi+"y"))

        tr = inst[2].split(",")
        tr = (int(tr[0]),int(tr[1]))

        tmp = alldep.get(dep,[])
        tmp.append([(depi),lambda x : (x[0]-tr[0],x[1]-tr[1])])
        alldep[dep] = tmp
        # equations.append(Eq(variables[depi][0]-tr[0],variables[dep][0]))
        # equations.append(Eq(variables[depi][1]-tr[1],variables[dep][1]))


        tmp = alldep.get(depi,[])
        tmp.append([(dep),lambda x : (x[0]+tr[0],x[1]+tr[1])])
        alldep[depi] = tmp
        equations.append(Eq(variables[dep][0]+tr[0],variables[depi][0]))
        equations.append(Eq(variables[dep][1]+tr[1],variables[depi][1]))

        


unknowns = [
    coord
    for name in variables
    for coord in variables[name]
]

solutions = solve(
    equations,(variables["X"][0],variables["X"][1]),dict = True
)
print(solutions)

solutions = solve(
    equations,unknowns,dict = True
)


print(solutions)


# print(rec("SHOVEL"))

# print(pos["X"])
# print(pos.get("X",None))



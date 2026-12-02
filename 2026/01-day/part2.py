#parti2

file = open("inputExemple.txt","r")
file = open("input.txt","r")
data = file.read()

datalist = data.split("\n")
cpt = {}

for d in datalist:
    cpt[d] = cpt.get(d,0) + 1

print(cpt)

def maxarg(c):
    maximum = None
    argument= None
    for i in c:
        if maximum == None or c[i] < maximum:
            maximum = c[i]
            argument = i
    return argument 

m1 = maxarg(cpt)
del cpt[m1]
m2 = maxarg(cpt)
del cpt[m2]
m3 = maxarg(cpt)
del cpt[m3]


print(m1,m2,m3)
res = int(m1)*int(m2)*int(m3)
print(res)
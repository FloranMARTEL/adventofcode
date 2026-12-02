#parti1

file = open("inputExemple.txt","r")
file = open("input.txt","r")
data = file.read()

datalist = data.split("\n")


cpt = {}

for d in datalist:
    cpt[d] = cpt.get(d,0) + 1

print(cpt)


def mymax(c):

    m = None
    arg= None
    for i in c:

        if m == None or c[i] > m:
            m = c[i]
            arg = i
    
    return arg 


m1 = mymax(cpt)
del cpt[m1]
m2 = mymax(cpt)
del cpt[m2]
m3 = mymax(cpt)
del cpt[m3]


print(m1,m2,m3)
res = int(m1)*int(m2)*int(m3)
print(res)
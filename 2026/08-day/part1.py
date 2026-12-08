#parti1

file = open("inputExemple.txt","r")
file = open("input.txt","r")
data = file.read()

datalist = data.split("\n")


rub = datalist[0].split(" ")[1]
start = int(datalist[1].split(" ")[2])
lenth = int(datalist[2].split(" ")[2])

i = 0

while True:

    part = rub[i:i+i+1]

    rub = rub + part[::-1]

    if len(rub) >= start + lenth:
        break

    i+=1


res = rub[start-1:start-1+lenth]
print(res)
print(len(res))
print(len(res))

# write a program to find greatest no from 4 nos

"""
mess 
lst = []
le = len(lst)
largest = 0
for i in range(1,le):










 a1 = int(input("write no 1: "))
 lst.append(a1)
 b2 = int(input("write no 2: "))
 lst.append(b2)
 c3 = int(input("write no 3: "))
 lst.append(c3)
 d4 = int(input("write no 4: "))
 lst.append(d4)

print(lst)




if + if + if → all conditions tested
if + elif + elif → first true condition wins



"""
# correct way



a = int(input("write no 1: "))

b= int(input("write no 2: "))

c = int(input("write no 3: "))

d = int(input("write no 4: "))


largest = a

if b > largest:
    largest = b
if c > largest:
    largest = c
if d > largest:
    largest = d

print(largest)






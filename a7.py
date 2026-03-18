# how dumb i am using i+1 to compare i already declared an smallest variabl 


"""

lst = [1,4,6,8,2,44,5,788,90,3456,556,45757,346,754456,546754,857,565,75785,4675,854,675,687,4634,56756]


len = len(lst)
smallest = lst[3]
for i in range(len):
 
  if i > i+1:
    smallest = i+1





print(smallest)

i am so dumb using another no instead of  declared variable  




"""








lst = [1,4,6,8,2,44,5,788,90,3456,556,45757,346,754456,546754,857,565,75785,4675,854,675,687,4634,56756]


length = len(lst)
smallest = lst[0]
for i in range(length):
 
  if lst[i] < smallest:
    smallest = lst[i]

print(smallest)
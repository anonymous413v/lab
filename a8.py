#  bubble sort 
# a bubble sort a array or list in ascending or descending manner or i a good manner by replaceing them like i > i+1 = i+1 , i



lst = [2,4,5,6,34,456,45,43764,56,546745,776,74,7576,365,7678,1,4,7546,8678,56,3632,53532,564,254,6347,54,867,2344,1312,312,31,231,2313,13131313131,313,2,345,45,67]
length = len(lst)



for i in range(length):
    for j in range(0 , length-i-1):
     if lst[j] > lst[j+1]:
        lst[j] , lst[j+1] = lst[j+1], lst[j]
       



print(lst)


# this is doubtful only
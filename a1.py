# find a no is prime or not a prime not a no divisble by its own or one


user = int(input("write a no to check if primne or not: "))


if user > 1:
    for i in range(2, user):
        if user % i == 0:
            print("no is not prime")
            break
    else:
        print("no is prime")


else:
    print("no is not prime")

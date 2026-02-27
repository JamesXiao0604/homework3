def James(x):

    if x == 0 or x == 1:
        return 1
    else:
        return x*James(x-1)
x = int(input("What is your number?"))
print("The factorial =", James(x))
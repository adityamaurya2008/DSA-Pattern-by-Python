n=int(input("Enter no. of times:"))
for i in range (0,n):
    for j in range(0,n-i-1):
        print(" ",end="")  #space
    for j in range (0,2*i+1):
        print("*",end="") #stars
    for j in range (0,n-i-1):
        print(" ",end="")  #space
    print("")
for i in range (0,n):
    for j in range (0,i):
        print(" ",end="")
    for j in range (0,2*n-2*i-1):
        print("*",end="")
    for j in range (0,i):
        print(" ",end="")
    print()     

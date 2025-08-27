# Given N print no of stars
"""
*********
"""
"""
n=int(input("enter the number: "))
for i in range(1,n+1):
    print("*",end=" ")
"""





"""
#star print line by line
* * * * *
* * * * *
* * * * *
* * * * *
"""
"""
n=int(input("enter the number: "))
m=int(input("enter the number: "))
for i in range(1,n+1):
    for j in range(1,m+1):
        print("*",end=" ")
    print()
"""




"""
#star print
*
**
***
****
*****
"""
"""
n=int(input("enter the number: "))
for i in range(1,n+1):
    for j in range(i):
        print("*",end=" ")
    print()
"""





#reverse star print
"""
*****
****
***
**
*
"""
"""
n=int(input("enter the number: "))
for i in range(1,n+1):
    for j in range(n+1-i):
        print("*",end=" ")
    print()
"""






"""print pattern  like this
1
1*
1*3
1*3*
"""
"""
n=int(input("enter the number: "))
for i in range(1,n+1):
    for j in range(1,i+1):
        if (j%2==0):
            print("*",end="")
        else:
            print(j,end="")
    print()
"""




""" print pattern 
*   *
*   *
*   *
*   *
"""
"""
n=int(input("enter the number: "))
for i in range(1,n+1):
    for j in range(1,n+1):
        if (j==1 or j==n):
            print("*",end="")
        else:
            print(" ",end="")
    print()
"""




""" print pattern
*     *
*    *
*   *
*  *
* *
"""
"""
n=int(input("enter the number: "))
for i in range(1,n+1):
    print("*",end="")
    for j in range(n+1-i):
        print(" ",end="")
    print("*",end="")
    print()
"""




""" print pattern
    *
   **
  ***
 ****
*****
"""
"""
n=int(input("enter the number: "))
for i in range(1,n+1):
    for j in range(n+1-i):
        print("_",end="")
    for j in range(i):
        print("*",end="")
    print()
"""




""" question print like this 
1
1*
1*3
1*3*
1*3*5
"""
"""n=int(input("enter the number: "))
for i in range(1,n+1):
    for j in range(1,i+1):
        if (j%2==0):
            print("*",end="")
        else:
            print(j,end="")
    print()
"""





""" print pattern
**********
****  ****
***    ***
**      **
*        *
"""
"""n=int(input("enter the number: "))
for i in range(1,n+1):  
    for j in range(n+1-i):
        print("*",end="")
    for j in range(2*(i-1)):
        print(" ",end="")
    for j in range(n+1-i):
        print("*",end="")
    print()
"""





""" print like this
*         *
**       **
***     ***
****   ****
***********
"""
"""
n=int(input("enter the number: "))
for i in range(1,n+1):  
    for j in range(i):
        print("*",end="")
    for j in range(2*n-2*i):
        print(" ",end="")
    for j in range(i):
        print("*",end="")
    print()"""






"""print like this
***********
****   ****
***     ***
**       **
*         *
*         *
**       **
***     ***
****   ****
***********
"""
"""
n=int(input("enter the number: "))
for i in range(1,n+1):  
    for j in range(n+1-i):
        print("*",end="")
    for j in range(2*(i-1)):
        print(" ",end="")
    for j in range(n+1-i):
        print("*",end="")
    print()
for i in range(1,n+1):  
    for j in range(i):
        print("*",end="")
    for j in range(2*(n-i)):
        print(" ",end="")
    for j in range(i):
        print("*",end="")
    print()
    """





""" print like this
1
12
123
1234
"""
"""
n=int(input("enter the number: "))
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end="")
    print()
    """






# print like this
"""1 2 3 4 
1 2 3 
1 2 
1
"""
"""
n=int(input("enter the number: "))
for i in range(1,n+1):
    for j in range(1,n+2-i):
        print(j,end=" ")
    print()
    """





# print like this
"""
1 
2 3 
4 5 6 
7 8 9 10 """
"""
n=int(input("enter the number: "))
k=1
for i in range(1,n+1):
    for j in range(1,i+1):
        print(k,end=" ")
        k=k+1
    print()
    """




# print like this
"""
* 
** 
*** 
**** 
***** 
**** 
*** 
** 
* 
"""


n=int(input("enter the number: "))
for i in range(1,n+1):
    for j in range(i):
        print("*",end="")
    print()
for i in range(n+1,0,-1):
    for j in range(i):
        print("*",end="")
    print()





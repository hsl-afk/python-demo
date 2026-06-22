# * * _ * *
# * _ _ _ *
# _ _ _ _ _
# * _ _ _ *
# * * _ * *
def diamond(n):
    for i in range(1,n-1):
        for j in range(n-i):
            print("*",end=" ")
        for k in range(1,2*i):
            print(" ",end=" ")
        for m in range(n-i):
            print("*",end=" ")
        print()

    for i in range(n-1,0,-1):
        for j in range(n-i):
            print("*",end=" ")
        for k in range(1,2*i):
            print(" ",end=" ")
        for m in range(n-i):
            print("*",end=" ")
        print()


def rev_diamond(n):
    for i in range(1,n-1):
        for j in range(n-i):
            print(" ",end=" ")
        for k in range(1,2*i):
            print("*",end=" ")
        for m in range(n-i):
            print(" ",end=" ")
        print()

    for i in range(n-1,0,-1):
        for j in range(n-i):
            print(" ",end=" ")
        for k in range(1,2*i):
            print("*",end=" ")
        for m in range(n-i):
            print(" ",end=" ")
        print()

def half_kaju_katri(n):
    for i in range(1,n+1):
        for j in range(0,i):
            if i==3 and j==1:
                print(" ",end=" ")
            elif i==4 and j==1:
                print(" ",end=" ")
            elif i==4 and j==2:
                print(" ",end=" ")
            else:
                print("*",end=" ")
        print()
        
def hollow_square(n):
    for i in range(0,n):
        for j in range(0,n):
            if i==0 or i==4 or j==0 or j==4:
                print("*",end=" ")
            else:
                print(" ",end=" ")
        print()
        
def kaju_katri_with_number(n):
    count = 1
    for i in range(1,n+1):
        for j in range(0,i):
            print(count,end=" ")
            count+=1
        print()



n = 5
while True:
    print("1 : diamond")
    print("2 : rev_diamond")
    print("3 : half kaju-katri")
    print("4 : hollow square")
    print("5 : kaju katri with numbers")
    choice = input("enter what you wanna do:")
    match choice:
        case "1":
            diamond(n)
        case "2":
            rev_diamond(n)
        case "3":
            half_kaju_katri(n)
        case "4":
            hollow_square(n)
        case "5":
            kaju_katri_with_number(n)
        case "quit":
            break
        case _:
            print("invalid choice")
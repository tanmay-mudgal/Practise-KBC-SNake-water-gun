print("Welcome to KBC")
a=[50,63,78,81,97,39,25,45,54,46]
b=[12,34,23,56,67,78,89,33,21,49]
c=[1,2,3,4]
n=1

p=0
q=0
r=0
while(n<11):
    import random
    x=random.randint(1,10)
    y=random.randint(1,10)
    z=random.randint(1,4)
    try:
        if z==1:
            print("find the sum of",a[x],"and",b[y])
            i=int(input("Enter answer"))
            if i==(a[x]+b[y]):
                print("Congratulations, You are correct. You won $100 for this question")
                p+=1
            else:
                print("Wrong answer")
        elif z==2:
            print("find the Difference of",a[x],"from",b[y])
            i=int(input("Enter answer"))
            if i==(-a[x]+b[y]):
                print("Congratulations, You are correct. You won $100 for this question")
                p+=1
            else:
                print("Wrong answer")
    
        elif z==3:
            print("find the Product of",a[x],"and",b[y])
            i=int(input("Enter answer"))
            if i==(a[x]*b[y]):
                print("Congratulations, You are correct. You won $500 for this question")
                q+=1
            else:
                print("Wrong answer")
    
        else:
            print("find the Quotient of",a[x],"divided by",b[y])
            i=float(input("Enter answer"))
            if i==(a[x]//b[y]):
                print("Congratulations, You are correct. You won $1000 for this question")
                r+=1
            else:
                print("Wrong answer")
    except IndexError:
        #continue
        print(IndexError)
        continue
    n+=1
    a.pop(x)
    b.pop(y)
s=100*p+500*q+1000*r
print("Thank you for participating")
print("You won $",s)

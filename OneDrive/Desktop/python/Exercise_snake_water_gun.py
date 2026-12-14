import random
s=1
w=2
g=3
n=int(input("Enter number of rounds"))
for i in range(1, n+1):
    m=random.randint(1,3)
    i=input("Enter your choice between snake,water and gun")
    if i=="snake":
        if m==1:
            print("Tie")
        elif m==2:
            print("Win")
        else:
            print("Lose")
    elif i=="water":
        if m==1:
            print("Lose")
        elif m==2:
            print("Tie")
        else:   
            print("Win")
    else:
        if m==1:
            print("Win")
        elif m==2:
            print("Lose")
        else:
            print("Tie")


# Solution
'''import random

def check(comp,user):
    if comp==user:
        return 0
    elif (comp==0 and user==1):
        return -1
    elif (comp==1 and user==2):
        return -1
    elif (comp==2 and user==0):
        return -1
    else:
        return 1
comp=random.randint(0,2)
user=int(input("0 for snake, 1 for water and 2 for gun"))
score=check(comp,user)
print(score)'''

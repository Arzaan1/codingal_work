print("welcome to the program that can check palindrome of the tuple")

def check(t):
    s=0
    e=len(t)-1
    sym =False
    while s<e:
        if(t[s]==t[e]):
            sym = True

        else:
            sym=False
            print("its not a palindrome")
            return


        s+=1
        e-=1

    if sym==True:
        print("your tuple is a palindrome")
    
    

t=(1,2,3,4,5,6,7,8,9,10,9,8,7,6,5,4,3,2,1)

check(t)

'''
li =["gyan", "arzaan", "rocker", "bob" "@65527@" "34567890"]
o/p-
rocker, bob, @65527@, 34567890
4

name = "n7y&YH78hm"
for i in name

'''

def ans(li):
    cou = 0
    empty =[]

    #we use loop to check if the strings of the list has a begining and end with same charecter or not


    for i in li:
        if len(i)>1 and i[0]==i[-1]: 
            cou+=1
            empty.append(i)

    print("the string with begining and end same are: ", empty)
    return cou

print("A program to check if a string starts and ends same!!!")

c = ans(["gyaN", "arzaan", "rockeR", "bob" "@65527@" "34567890"])
print(f"there are {c} items in the list that start and end the same")
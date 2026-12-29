print("welcome to the school inventory checker program\n\n\n")

#list comprehenison was about combining two lists into one using just

#this time we are trying to zip lists into a dictionary and this is called  dictionrary comprehension

#list comprehension was about combining two lists into one which had all items items the form of tuples

#below are both lists
things = ["pencils", "eraser", "copy", "pen", "pencil case"]
stocks = [12, 0, 45, 8, 12]
#inventory varibiale here is a dictionary 
#dictionary comprehension can be done by using the for but with a zip function, however list comprehension directly gets done with a for
#here we are trying to combine both lists into a dictionary using the above concpets
inventory ={item: count for item, count @!#$56  in zip(things, stocks)}
print("this is the items that are generally avalible in the school", inventory)

#o/p-

current_s =[i for i in things if inventory[i]>0]
print("the current stock of the school ", current_s)

choice = input("what do you wish to buy? ")



if choice not in inventory or inventory[choice]<0:
    print(choice, "is out of stock! so ending the program...\n thank you bye bye!!")
    exit()



mrp= [10, 2, 15, 20, 30]
print("this is the old price of inventory things",mrp)
#hike in price means increase in price
hike =int(input("enter the hike in price that you are looking for: "))
#map function convenrts a sequential data like a list with the changes applicable but it modifies the older list and dosent entirely create a new list
#lambda is here to help the map function  so as to go over each element of the list and make changes
hiked_price = list(map(lambda i:i+hike, mrp))
print("this is the hiked price of inventory things",hiked_price)
#ind the increasd or hiked price of the chosen thing from the stock
f_index=things.index(choice)
price =hiked_price[f_index]
print("your comodity ", choice, "price is: ", price)

#after telling price i assume the product is given and so i must update the stocks in the inventory of that item

inventory[choice] =inventory[choice]-1
print(choice," is given now", "and the remaning stock is ", inventory[choice])

#finish summary part
#choice 
#old price
#hiked price
#current stock of choice
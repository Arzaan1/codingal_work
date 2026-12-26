#list comprehenison was about combining two lists into one using just

#this time we are trying to zip lists into a dictionary and this is called  dictionrary comprehension

#list comprehension was about combining two lists into one which had all items items the form of tuples

#below are both lists
things = ["pencils", "eraser", "copy"]
stocks = [12, 0, 45]
#inventory varibiale here is a dictionary 
inventory ={item: count for item, coint in zip(things stocks)}
print()


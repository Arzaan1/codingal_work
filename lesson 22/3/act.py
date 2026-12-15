print("welcome to the program that plays with a list!")

a=[234567890,1873,13876,17389,41356789,2748,4526,189037,81973]

print("this the list : ", a)

sum =0

for num in a:
    sum+=num

print("the sum of the list numbers are equal to: ",sum)

average=sum//len(a)

print("the average of the numbers are: ", average)

a.sort()

print(a)

print("this is the biggest number in the list: ", a[8],a[-1],a[len(a)-1])

print("this is the smalest number in the list: ", a[0])


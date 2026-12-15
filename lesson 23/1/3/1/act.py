weather=[1,0,0,0,1,1,0]

sunny=0

rainy=0

for i in range(len(weather)):
    if (weather[i]==1):
        sunny+=1
    else:
        rainy+=1

if(sunny>rainy):
    print("its a sunny weather")
else:
    print("be careful take un umbrella")
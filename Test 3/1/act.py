print("welcome to the student grade book program")

a =input("what class are you? A or B? ")


while True:

 if a=="a":
    ca= input("taking you to class a!\n To check student name type name(number) ")

 ab={"name1":"lila score78/100", "name2":"james score53/100", "name3":"jane score87/100", "name4":"fredscore98/100", "name5":"lisa score93/100" }
 
 if ca=="name1":
  print(ab["name1"])  

 if ca=="name2":
  print(ab["name2"])  

 if ca=="name3":
  print(ab["name3"])  

 if ca=="name4":
  print(ab["name4"])  

 if ca=="name5":
  print(ab["name5"])  
 
 d = input("do you want to end program?")

 if d=="no":
   print()

 else:
   exit()

 break


while True:


 if a=="b":
    print("talking you to class b!")
 m= 68+74+92+85+88/5

 print(f"the average of your class is{m}")

 if a=="b":
    w = input("taking you to class b!\n To check student name type name(number) ")

 ab={"name1":"sam score68/100", "name2":"max score74/100", "name3":"tom score92/100", "name4":"amy score85/100", "name5":" jack score88/100"  }
 
 if w=="name1":
  print(ab["name1"])  

 if w=="name2":
  print(ab["name2"])  

 if w=="name3":
  print(ab["name3"])  

 if w=="name4":
  print(ab["name4"])  

 if w=="name5":
  print(ab["name5"])  
 
 d = input("do you want to end program?")

 if d=="no":
   print()

 else:
   exit()

 break
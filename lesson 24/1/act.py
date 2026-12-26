print("this program fliltres out the duplicates in a dictionary!!!!")

data = {"std1" : {
    "name": "arzaan",
    "grade": 7,
    "strength": "maths",
    "school": "qatar international school"
},
 "std2" : {
 "name": "gyan",
 "grade": 7,
 "strength": "coding",
 "school": "local pvt school"

},
 "std3" : {
 "name": "harry potter",
 "grade": "x",
 "strength": "magic",
 "school": "hordward public school"
},
 "std4" : {
 "name": "arzaan",
 "grade": 7,
 "strength": "maths",
 "school": "qatar international school"

  },
        }


res ={}
key_1 = []

for std, details in data.items():
    uniq_key = (details["name"], details["grade"], details["strength"], details["school"])

    if uniq_key not in key_1:
        key_1.append(uniq_key)
        res[std]=details




for std, d in res.items():
    print(std, ": ", d)
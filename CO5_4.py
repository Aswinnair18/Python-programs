import csv
f = open("D:\MCA2026-2028\Aswin P\Python\CO5\Data.csv", "r") 
content=csv.reader(f)
for i in content: 
    print (i[1])

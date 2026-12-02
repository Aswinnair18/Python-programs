import csv
student_Data =[ {"id":101, "Name":"arjun", "grade":"A+" }, {"id":102, "Name":"aswin", "grade":"B+"} , {"id":103, "Name":"adhvaith", "grade":"C+"} ]
with open ("dict.csv","w", newline="") as file:
    writer=csv.DictWriter(file,fieldnames=["id", "Name", "grade"])
    writer.writeheader()
    writer.writerows(student_Data)
with open ("dict.csv","r") as file:
    for i in csv.reader(file):
        print(i)
     


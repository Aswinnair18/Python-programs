
with open("D:\MCA2026-2028\Aswin P\Python\CO5\Poem.txt", "r") as f1, open("odd.text","w") as f2:
    count=1
    for lines in f1:
        if count%2!=0:
            f2.write(lines)
        count=count+1 
print("oddline copied")
    


records = [
{'name':"rice","price":120,"category":"grocery"},
{'name':"sugar","price":220,"category":"grocery"},
{'name':"wheat","price":320,"category":"grocery"},
{'name':"cereal","price":420,"category":"grocery"},
]
with open("grocery.txt","w") as f:
    f.write("ID\t\tName\t\tPrice\t\tCategory\n")
    i=1
    for item in records:
        f.write(f"{i}\t\t{item['name']}\t\t{item['price']}\t\t\t{item['category']}\n")
        i=i+1
with open("grocery.txt","r") as f1:
    lines=f1.readlines()
    for line in lines:
        line=line.replace("\t\t\t"," ").replace("\t\t"," ").replace("\t"," ").replace("\n","")
        print (line)
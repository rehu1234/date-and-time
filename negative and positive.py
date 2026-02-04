values=["10","-10","-8","1","-4","3","5"]
positive_values=[]
negative_values=[]
for value in values:
    num=int(value)
    if num>0:
        positive_values.append(value)
    else:
        negative_values.append(value)
print(f"positive_values:{positive_values}")
print(f"negative_values:{negative_values}")
values=["3","15","9","12","1","22","31"]
even_values=[]
odd_values=[]
for value in values:
    num=int(value)
    if num %2==0:
        even_values.append(value)
    else:
        odd_values.append(value)
print(f"even_values:{even_values}")
print(f"odd_values:{odd_values}")
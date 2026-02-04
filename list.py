frontend=["html","css","javascript"]
print(f"first time:{frontend}")
#append,#insert
frontend.append("bootstrap")
frontend.insert(0,"angular")
print(f"After append and insert:{frontend}")
#delete
frontend.remove("angular")
del frontend[0]
print(f"After delete:{frontend}")
#modify
frontend[1]="react"
print(f"After modify:{frontend}")
frontend.append("React")
print(f"After appened:{frontend}")
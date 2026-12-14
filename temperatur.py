numdays=int(input("enter the number of days"))
total=0
temp=[]
for i in range(numdays):
    nextday=int(input("day"+str(i+1)+"'s temp : "))
    temp.append(nextday)
    total=total+temp[i]
    avg=round(total/numdays,2)
print(temp)
print(f"the avg temp is {avg}:")
above=0
if temp[i]>avg:
    above+=1
    print(above)

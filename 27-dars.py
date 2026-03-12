#29.01,2025
#mavzu:
#uyga vazifani tahlil qilish

xMax = 9
xMin = 1
yMax = 9
yMin = 1
count=1
for x in range(1,10):
    print()
    for y in range(1,10):
        if x==1 or y==yMax:
            print(count, end="   ")
            count+=1
        elif x==2:
            print(31+y, end="  ")
        elif x==3 and y>yMin and y<yMax-1:
            print(54+y, end="  ")
        elif x==4 and yMin+1 and y<yMax-2:
            print(69+y, end="  ")
        elif x==5 and y>yMin+2 and y<yMax-3:
            print(76+y, end="  ")
        elif x==6 and y>yMin+2 and y<yMax-2:
            print(83-y, end="  ")
        elif x==7 and y>yMin+1 and y<yMax-1:
            print(72-y, end="  ")
        elif x==8 and y>yMin:
            print(53-y, end="  ")
        elif x==9 and y<yMax:
            print(26-y, end="  ")
        elif x>xMin+1 and y==yMin:
            print(34-x, end="  ")
        elif x>xMin+2 and y==yMin+1:
            print(59-x, end="  ")
        elif x>xMin+3 and y==yMin+2:
            print(76-x, end="  ")
        elif x>xMin+1 and y==yMax-1:
            print(37+x, end="  ")
        elif x>xMin+2 and y==yMax-2:
            print(58+x, end="  ")
        elif x==xMin+4 and y==yMax-3:
            print(71+x, end="  ")
        else:
            print("", end="    ")
            